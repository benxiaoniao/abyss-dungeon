from PIL import Image

TARGETS = ["火镰", "骨钉", "旧盾", "秤砣", "铁镐"]

for name in TARGETS:
    p = f"素材/自绘/藏品_{name}.png"
    im = Image.open(p).convert("RGBA")
    alpha = im.split()[3]
    # 只按“真有不透明”的像素裁边，避免半透明光晕把整张图撑满
    mask = alpha.point(lambda a: 255 if a > 24 else 0)
    bb = mask.getbbox()
    if bb:
        im = im.crop(bb)
    w, h = im.size
    side = max(w, h) + int(max(w, h) * 0.1)
    canvas = Image.new("RGBA", (side, side), (0, 0, 0, 0))
    canvas.paste(im, ((side - w) // 2, (side - h) // 2), im)
    canvas.resize((128, 128), Image.LANCZOS).save(p)
    print(p, "ok", im.size)
