"""最小例子：演示怎么调用，不代表风格。run example/example.py 输出文件夹"""
import sys, shutil, pathlib
import numpy as np
from strokes import *
O=pathlib.Path(sys.argv[1]); O.mkdir(parents=True,exist_ok=True); H=pathlib.Path(__file__).parent
R={}
def pen(i,d,w,a=None,b=None): g=ribbon(d,w,a,b); R[i]=[g,*ribbon.last]
# 上
pen('a1','M300 180 L300 600',84,0,None); pen('a2','M300 360 L450 350',70,90,90)
# 山：底横和“上”的长横共用一笔
pen('b1','M860 120 L860 600',92,0,None); pen('b2','M660 330 L660 600',76,0,None); pen('b3','M1060 300 L1060 600',76,0,None)
pen('g','M120 640 C480 600 760 660 1200 630',[(0,60),(.5,96),(1,70)],90,90)
base=R['g'][0].buffer(12)                      # 主笔外扩，从其余笔画减掉 = 等宽缝
for i in R:
    if i!='g': R[i][0]=max(polys(soften(R[i][0].difference(base),3)),key=lambda p:p.area)
export(O/'data.js',R)
(O/'example.svg').write_text(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1320 800"><path d="{svgd(unary_union([g for g,_,_ in R.values()]))}"/></svg>')
shutil.copy(H/'example.html',O); shutil.copy(H.parent/'anim.js',O)
