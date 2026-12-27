"""SVG 出图与自查（用本机 Chrome）。
  svg.py png   标志.svg 输出.png [宽度=2400]
  svg.py check 标志.svg 输出.png            原图 / 128 / 64 像素并排，并列出碎片与外部依赖；有问题时退出码为 1
                                             小字放进 <g data-small>，查碎片时会略过它们
  svg.py compare 输出.png 参考图… -- 成品.svg…  上排参考、下排成品，按文件名标注
"""
import re, sys, io
from pathlib import Path
from playwright.sync_api import sync_playwright
from PIL import Image, ImageDraw, ImageFont

def shots(jobs):
    """jobs: [(svg 路径, 宽[, True=藏起小字])] → [Image]"""
    out=[]
    with sync_playwright() as p:
        b=p.chromium.launch(channel='chrome')
        for f,w,*hide in jobs:
            s=Path(f).read_text(encoding='utf-8'); s=s[s.index('<svg'):]
            head=re.match(r'<svg[^>]*>',s)[0]; vb=re.search(r'viewBox="([^"]+)"',head)
            assert vb,f'{f} 缺少 viewBox'
            _,_,W,H=map(float,re.split(r'[\s,]+',vb[1].strip())); h=round(w*H/W)
            new=re.sub(r'\s(width|height)="[^"]*"','',head).replace('<svg',f'<svg width="{w}" height="{h}"',1)
            g=b.new_page(viewport={'width':w,'height':h})
            g.set_content('<style>*{margin:0}body{background:#fff}svg{display:block}'+('[data-small]{display:none}' if any(hide) else '')+'</style>'+new+s[len(head):])
            out.append(Image.open(io.BytesIO(g.screenshot())).convert('RGB')); g.close()
        b.close()
    return out

CJK=['/System/Library/Fonts/STHeiti Medium.ttc','/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc','/usr/share/fonts/noto-cjk/NotoSansCJK-Regular.ttc']
def font(size):
    """只用来写对比图上的标注；没有中文字体时退回默认字体"""
    f=next((f for f in CJK if Path(f).exists()),None)
    return ImageFont.truetype(f,size) if f else ImageFont.load_default(size)

def label(im,xy,t,size=26): ImageDraw.Draw(im).text(xy,t,fill='#111',font=font(size))

def specks(im,limit=2.5e-5,floor=5):
    """找出面积极小的孤立色块：多半是切缝留下的碎片，或快要粘死的小孔。不超过 floor 像素的是刻线尖端的锯齿，略过。返回 [(x%, y%, 像素)]"""
    import numpy as np
    from scipy import ndimage as nd
    a=np.asarray(im).astype(int); res=[]
    ink=a.sum(2)<384
    for m in (ink,~ink):
        lab,n=nd.label(m)
        if not n: continue
        area=nd.sum(m,lab,range(1,n+1))
        for i,s in enumerate(area,1):
            if floor<s<limit*m.size:
                y,x=nd.center_of_mass(m,lab,i); res.append((round(100*x/m.shape[1],1),round(100*y/m.shape[0],1),int(s)))
    return res

def main():
    cmd,*a=sys.argv[1:]
    if cmd=='png': shots([(a[0],int(a[2]) if len(a)>2 else 2400)])[0].save(a[1])
    elif cmd=='compare':
        i=a.index('--'); refs,works=a[1:i],a[i+1:]; assert refs and works,'-- 前面放参考，后面放成品'
        rows=[([Image.open(f).convert('RGB') for f in refs],refs,620),(shots([(f,1200) for f in works]),works,960)]
        B=Image.new('RGB',(3000,1800),'#e8e8e8'); y=30
        for ims,names,h in rows:
            w=(3000-30)//len(ims)-30
            for k,(im,f) in enumerate(zip(ims,names)):
                im.thumbnail((w,h),Image.LANCZOS) if im.width>w or im.height>h else None
                x=30+k*(w+30); B.paste(im,(x+(w-im.width)//2,y+(h-im.height)//2)); label(B,(x,y+h+12),Path(f).stem,34)
            y+=h+90
        B.save(a[0])
    elif cmd=='check':
        big,m,s,core=shots([(a[0],1600),(a[0],128),(a[0],64),(a[0],1600,True)]); bad=[]
        src=Path(a[0]).read_text(encoding='utf-8')
        for tag,why in (('<text','文字还没转成轮廓'),('<image','嵌了位图'),('url(http','引用了外部资源')):
            if tag in src: bad.append(f'{why}（{tag}）')
        sp=specks(core)
        if len(sp)>60: bad.append(f'有 {len(sp)} 处小点，像印刷颗粒，碎片没法自动查，请放大看边缘'); sp=[]
        bad+= [f'疑似碎片或糊住的小孔：横 {x}% 竖 {y}%，{n} 像素' for x,y,n in sp[:12]]
        if len(sp)>12: bad.append(f'……共 {len(sp)} 处，小字里的可以忽略')
        B=Image.new('RGB',(1600+560,max(big.height,700)),'#fff'); B.paste(big,(0,0)); d=ImageDraw.Draw(B)
        for x,y,_ in sp: X,Y=x*16,y*big.height/100; d.ellipse([X-22,Y-22,X+22,Y+22],outline='#FF2D55',width=4)
        z=m.resize((384,round(m.height*3)),Image.NEAREST); B.paste(z,(1660,40)); y=60+z.height
        label(B,(1660,y),'128 像素（放大 3 倍 / 原大）'); B.paste(m,(1660,y+50)); B.paste(s,(1860,y+50)); label(B,(1660,y+70+m.height),'右侧为 64 像素')
        B.save(a[1]); print('\n'.join(bad) or '自查通过：没有外部依赖。字形对错和好不好看要打开图看。'); sys.exit(bool(bad))
    else: sys.exit(__doc__)
if __name__=='__main__': main()
