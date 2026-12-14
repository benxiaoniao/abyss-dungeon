from PIL import Image

TARGETS = ["素材/自绘/藏品_缝线.png", "素材/自绘/藏品_钟摆.png", "素材/自绘/藏品_狱卒哨.png"]

for p in TARGETS:
    im = Image.open(p).convert("RGBA")
    bb = im.split()[3].getbbox()
    if bb:
        im = im.crop(bb)
    w, h = im.size
    side = max(w, h) + int(max(w, h) * 0.1)
    canvas = Image.new("RGBA", (side, side), (0, 0, 0, 0))
    canvas.paste(im, ((side - w) // 2, (side - h) // 2), im)
    canvas.resize((128, 128), Image.LANCZOS).save(p)
    print(p, "ok")
