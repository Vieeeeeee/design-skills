"""骨架造字工具：每一笔 = 中心线 + 粗细曲线 + 切口方向；再做避让切缝、整体斜切、微圆角。"""
import math, re, numpy as np
from shapely.geometry import Polygon, LineString, Point, box
from shapely.ops import unary_union
from shapely import affinity

def bez(d, step=4):
    """只支持绝对坐标 M/L/C/Q，返回等距点列"""
    tok=re.findall(r'[MLCQ]|-?\d+\.?\d*',d); i=0; P=[]; cur=None; cmd=None
    def num():
        nonlocal i; v=float(tok[i]); i+=1; return v
    while i<len(tok):
        if tok[i] in 'MLCQ': cmd=tok[i]; i+=1
        n={'M':1,'L':1,'Q':2,'C':3}[cmd]
        q=[np.array([num(),num()]) for _ in range(n)]
        if cmd=='M': P.append(q[0])
        else:
            ts=np.linspace(0,1,80)[1:]
            for t in ts:
                if cmd=='L': p=cur+(q[0]-cur)*t
                elif cmd=='Q': p=(1-t)**2*cur+2*(1-t)*t*q[0]+t*t*q[1]
                else: p=(1-t)**3*cur+3*(1-t)**2*t*q[0]+3*(1-t)*t*t*q[1]+t**3*q[2]
                P.append(p)
        cur=q[-1]
    P=np.array(P); s=np.r_[0,np.cumsum(np.hypot(*np.diff(P,axis=0).T))]
    k=np.r_[True,np.diff(s)>1e-6]; P,s=P[k],s[k]
    u=np.linspace(0,s[-1],max(8,int(s[-1]/step)))
    return np.c_[np.interp(u,s,P[:,0]),np.interp(u,s,P[:,1])]

def ribbon(d, w, cut0=None, cut1=None, off=0):
    """w: 常数或 [(t,宽)...]；cut0/cut1: 端口切线角度(度)，None=垂直于笔画"""
    c=bez(d); n=len(c); t=np.linspace(0,1,n)
    W=np.full(n,float(w)) if np.isscalar(w) else np.interp(t,[a for a,_ in w],[b for _,b in w])
    if not np.isscalar(w):
        k=max(3,n//10)|1; pad=np.pad(W,k//2,mode='edge'); W=np.convolve(pad,np.ones(k)/k,'valid')
    ext=[]
    cc,ww=c,W
    if cut0 is not None:
        v=c[0]-c[3]; v/=np.hypot(*v); cc=np.vstack([c[0]+v*W[0]*1.5,cc]); ww=np.r_[W[0],ww]; ext.append((c[0],cut0,-v,W[0]))
    if cut1 is not None:
        v=c[-1]-c[-4]; v/=np.hypot(*v); cc=np.vstack([cc,c[-1]+v*W[-1]*1.5]); ww=np.r_[ww,W[-1]]; ext.append((c[-1],cut1,-v,W[-1]))
    T=np.gradient(cc,axis=0); T/=np.hypot(T[:,0],T[:,1])[:,None]; N=np.c_[-T[:,1],T[:,0]]
    A,B=cc+N*ww[:,None]/2,cc-N*ww[:,None]/2
    quads=[Polygon([A[i],A[i+1],B[i+1],B[i]]).buffer(.01) for i in range(len(cc)-1)]
    g=unary_union([q for q in quads if q.is_valid and q.area>0])
    ribbon.last=(cc,ww)
    for p,ang,inn,wd in ext:   # 只切端口附近，不影响同一笔的其他部分
        a=math.radians(ang); u=np.array([math.cos(a),math.sin(a)])*3000; m=np.array([-u[1],u[0]])
        if np.dot(m,inn)>0: m=-m
        g=g.difference(Polygon([p-u,p+u,p+u+m,p-u+m]).intersection(Point(*p).buffer(wd*1.75)))
        g=max(polys(g),key=lambda q:q.area)
    return g.buffer(.6).buffer(-.6)

def poly(d): return Polygon(bez(d,3)).buffer(0)
def soften(g,r=3): return g.buffer(-r).buffer(2*r).buffer(-r)
def shear(g,k,y0=700): return affinity.affine_transform(g,[1,-k,0,1,k*y0,0])
def polys(g):
    if g.is_empty: return []
    return [p for p in (g.geoms if hasattr(g,'geoms') else [g]) if p.geom_type=='Polygon' and p.area>60]
def svgd(g):
    o=[]
    for p in polys(g):
        for r in [p.exterior,*p.interiors]: o.append('M'+'L'.join(f'{x:.1f} {y:.1f}' for x,y in r.coords[:-1])+'Z')
    return ''.join(o)

def text(s,font,size,x,y,track=0,skew=0,anchor='l',index=0):
    """文字转轮廓，成品不依赖字体；.ttc 里有多套字，用 index 选"""
    from fontTools.ttLib import TTFont
    from fontTools.pens.recordingPen import DecomposingRecordingPen
    f=TTFont(font,fontNumber=index if str(font).lower().endswith(('.ttc','.otc')) else -1); gs=f.getGlyphSet(); cm=f.getBestCmap(); k=size/f['head'].unitsPerEm
    out=[]; cx=0
    for ch in s:
        n=cm[ord(ch)]; pen=DecomposingRecordingPen(gs); gs[n].draw(pen); d=''
        T=lambda p:f'{cx+p[0]*k+skew*p[1]*k:.2f} {-p[1]*k:.2f}'
        for op,a in pen.value:
            if op=='moveTo': d+='M'+T(a[0])
            elif op=='lineTo': d+='L'+T(a[0])
            elif op=='curveTo': d+='C'+' '.join(map(T,a))
            elif op=='qCurveTo':
                a=list(a)
                for i in range(len(a)-1):
                    e=a[i+1] if i==len(a)-2 else ((a[i][0]+a[i+1][0])/2,(a[i][1]+a[i+1][1])/2)
                    d+='Q'+T(a[i])+' '+T(e)
            elif op=='closePath': d+='Z'
        out.append(d); cx+=gs[n].width*k+track
    w=cx-track; ox=x-(w if anchor=='r' else w/2 if anchor=='m' else 0)
    return [dict(d=d,x=ox,y=y) for d in out if d], w

def export(path, strokes, k=0, y0=700, texts=()):
    """把骨架字写成动画数据 data.js。strokes: {id: (形, 中心线点, 沿途粗细)}；k/y0 与 shear() 相同"""
    import json
    ring=lambda r:[[round(x,1),round(y,1)] for x,y in LineString(r).segmentize(9).coords[:-1]]
    pl=lambda g:[[ring(r) for r in [p.exterior,*p.interiors]] for p in polys(g)]
    sh=lambda P:np.c_[P[:,0]-k*(P[:,1]-y0),P[:,1]]
    d=dict(strokes={i:dict(shape=pl(g),c=np.round(sh(np.asarray(c)),1).tolist(),w=np.round(w,1).tolist()) for i,(g,c,w) in strokes.items()},
           union=pl(soften(unary_union([g for g,_,_ in strokes.values()]),2)),text=list(texts))
    open(path,'w').write('window.DATA='+json.dumps(d,separators=(',',':')))
