#!/usr/bin/env -S uv run -q --no-project --script
# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy","scipy","pillow"]
# ///
"""量海报有多少干净留白：air.py 图1 [图2 …]
把图分成小格，几乎没有边缘和细节的格子算干净。
对照（2026-12-28 实测）：32 张好海报中间值 24%，最舒服的几张 24%–27%；用户觉得太满的 9%–14%，觉得太空的 56%。"""
import sys
import numpy as np
from PIL import Image, ImageFilter
from scipy import ndimage as N

if len(sys.argv) < 2:
    sys.exit(__doc__)
for p in sys.argv[1:]:
    try:
        im = Image.open(p).convert('RGB')
    except Exception:
        continue
    h = max(20, round(im.height * 600 / im.width / 20) * 20)
    a = np.asarray(im.resize((600, h), Image.LANCZOS).filter(ImageFilter.GaussianBlur(2.2)).convert('LAB')).astype(float)
    g = sum(np.hypot(N.sobel(a[..., c], 0), N.sobel(a[..., c], 1)) for c in range(3)) / 8
    c = (g < 6).reshape(h // 20, 20, 30, 20).mean((1, 3)) > .97
    lab, n = N.label(c)
    big = max(N.sum(c, lab, range(1, n + 1))) / c.size if n else 0
    v = c.mean()
    print(f"{'偏满' if v < .2 else '刚好' if v <= .4 else '偏空(安静款到 50% 都行)' if v <= .5 else '偏空'}  干净留白 {v:.0%}，最大一整块 {big:.0%}  {p}")
