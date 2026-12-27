"""把动画页面渲成视频（用本机 Chrome + ffmpeg）。页面提供 window.seek(秒)，画面只由时间决定。
  render.py 页面.html 输出.mp4 时长            正片 60fps，自动分 3 段并行
  render.py 页面.html 抽帧.jpg 时长            48 格拼图，先看这个再渲正片
  render.py 页面.html 某一帧.png 秒数          单帧
页面里有 <canvas> 就取画布；没有（例如直接动 SVG）就截整页，尺寸用环境变量 SIZE=1920x1440
"""
import sys,os,base64,subprocess,pathlib,tempfile
from playwright.sync_api import sync_playwright
if len(sys.argv)<4: sys.exit(__doc__)
src,out,dur=sys.argv[1],sys.argv[2],float(sys.argv[3]); kind=pathlib.Path(out).suffix.lower()
N=3; part=os.environ.get('PART'); W,H=map(int,os.environ.get('SIZE','1920x1440').split('x'))
if kind=='.mp4' and part is None:
    with tempfile.TemporaryDirectory() as d:
        ps=[subprocess.Popen([sys.executable,__file__,src,f'{d}/{i}.mp4',str(dur)],env={**os.environ,'PART':str(i)}) for i in range(N)]
        assert all([q.wait()==0 for q in ps]),'有分段失败'
        open(f'{d}/l.txt','w').write(''.join(f"file '{d}/{i}.mp4'\n" for i in range(N)))
        subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',f'{d}/l.txt','-c','copy','-movflags','+faststart',out],check=True)
    n=subprocess.run(['ffprobe','-v','error','-count_packets','-select_streams','v','-show_entries','stream=nb_read_packets','-of','csv=p=0',out],capture_output=True,text=True).stdout.strip().strip(',')
    assert int(n)==round(dur*60),f'帧数不对：{n}'; print(f'{out}：{n} 帧，60fps'); sys.exit()
with sync_playwright() as p:
    b=p.chromium.launch(channel='chrome'); g=b.new_page(viewport={'width':W,'height':H}); errs=[]; g.on('pageerror',lambda e:errs.append(str(e)))
    g.goto(pathlib.Path(src).resolve().as_uri()+'#r'); g.wait_for_timeout(500); assert not errs,errs
    canvas=g.evaluate("!!document.querySelector('canvas')")
    def frame(t):
        if canvas: u=base64.b64decode(g.evaluate("t=>{seek(t);return document.querySelector('canvas').toDataURL()}",t).split(',')[1])
        else: g.evaluate('t=>{seek(t)}',t); u=g.screenshot()
        assert not errs,errs
        return u
    if kind=='.png': pathlib.Path(out).write_bytes(frame(dur))
    else:
        sheet=kind!='.mp4'; T=48 if sheet else round(dur*60); k=int(part or 0); fr=range(T) if sheet else range(T*k//N,T*(k+1)//N); fps=T/dur if sheet else 60
        cmd=['ffmpeg','-v','error','-y','-f','image2pipe','-framerate',str(fps),'-c:v','png','-i','-']
        cmd+=['-vf','scale=480:-2,tile=6x8','-frames:v','1',out] if sheet else ['-c:v','libx264','-crf','4','-x264-params','aq-mode=3:deadzone-inter=4:deadzone-intra=4','-preset','slow','-vf','pad=ceil(iw/2)*2:ceil(ih/2)*2,scale=out_color_matrix=bt709','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709',out]
        f=subprocess.Popen(cmd,stdin=subprocess.PIPE)
        for i in fr:
            try: f.stdin.write(frame(i/fps))
            except BrokenPipeError: break
        f.stdin.close(); assert f.wait()==0,'ffmpeg 失败'
    b.close()
