"""裁掉透明留白 + 留 6% 边距 + 缩到 128×128（0.7.0 进阶徽章用）。"""
import glob
from PIL import Image

for p in sorted(glob.glob("素材/自绘/进阶_*.png")):
    im = Image.open(p).convert("RGBA")
    bb = im.getbbox()
    if bb:
        im = im.crop(bb)
    w, h = im.size
    side = max(w, h) + int(max(w, h) * 0.12)
    canvas = Image.new("RGBA", (side, side), (0, 0, 0, 0))
    canvas.paste(im, ((side - w) // 2, (side - h) // 2))
    canvas.resize((128, 128), Image.LANCZOS).save(p)
    print(p, "ok")
