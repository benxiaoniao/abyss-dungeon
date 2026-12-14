from PIL import Image

TARGETS = ["勇者", "狂战士", "游侠", "提灯人", "焚灯者", "掘墓人"]

for name in TARGETS:
    p = f"素材/自绘/头像_{name}.png"
    im = Image.open(p).convert("RGBA")
    alpha = im.split()[3]
    mask = alpha.point(lambda a: 255 if a > 24 else 0)
    bb = mask.getbbox()
    if bb:
        im = im.crop(bb)
    w, h = im.size
    side = max(w, h) + int(max(w, h) * 0.06)
    canvas = Image.new("RGBA", (side, side), (0, 0, 0, 0))
    canvas.paste(im, ((side - w) // 2, (side - h) // 2), im)
    canvas.resize((160, 160), Image.LANCZOS).save(p)
    print(p, "ok", im.size)
