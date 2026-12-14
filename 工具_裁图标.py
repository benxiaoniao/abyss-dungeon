from PIL import Image

im = Image.open(r'素材\自绘\图标_新.png').convert('RGBA')
box = im.split()[3].getbbox()
im = im.crop(box)
w, h = im.size
side = max(w, h)
pad = int(side * 0.06)
canvas = Image.new('RGBA', (side + pad * 2, side + pad * 2), (0, 0, 0, 0))
canvas.paste(im, ((side - w) // 2 + pad, (side - h) // 2 + pad), im)
icon = canvas.resize((512, 512), Image.LANCZOS)
icon.save(r'素材\自绘\图标.png')
icon.save(r'素材\自绘\图标.ico', sizes=[(16, 16), (24, 24), (32, 32), (48, 48), (64, 64), (128, 128), (256, 256)])
print('ok', box, icon.size)
