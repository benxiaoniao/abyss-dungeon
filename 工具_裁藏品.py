"""0.8.0 新藏品图处理：去白底 → 裁透明留白 → 留 10% 边距 → 缩到 128×128。"""
from PIL import Image

TARGETS = ["素材/自绘/藏品_影步靴.png", "素材/自绘/藏品_骨算盘.png"]

for p in TARGETS:
    im = Image.open(p).convert("RGBA")
    px = im.load()
    w, h = im.size
    # 白底变透明：接近纯白且四周连通的像素（这里直接按亮度阈值，避免误伤主体亮部）
    for y in range(h):
        for x in range(w):
            r, g, b, a = px[x, y]
            if r > 244 and g > 244 and b > 244:
                px[x, y] = (r, g, b, 0)
    bb = im.getbbox()
    if bb:
        im = im.crop(bb)
    w, h = im.size
    side = max(w, h) + int(max(w, h) * 0.1)
    canvas = Image.new("RGBA", (side, side), (0, 0, 0, 0))
    canvas.paste(im, ((side - w) // 2, (side - h) // 2))
    canvas.resize((128, 128), Image.LANCZOS).save(p)
    print(p, "ok")
