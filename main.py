from PIL import Image
import os

src = 'photo'
mark = Image.open('mark/jpa.png').convert('RGBA')
os.makedirs('final', exist_ok=True)

log = open('log.txt', 'a', encoding='utf-8')

for name in os.listdir(src):
    if not name.lower().endswith(('.png','.jpg','.jpeg')):
        continue
    try:
        img = Image.open(os.path.join(src, name)).convert('RGBA')
        w, h = img.size
        scale = min(1080 / w, 1080 / h)
        nw, nh = int(w * scale), int(h * scale)
        resized = img.resize((nw, nh), Image.Resampling.LANCZOS)
        canvas = Image.new('RGBA', (1080, 1080), (0,0,0,0))
        canvas.paste(resized, ((1080 - nw)//2, (1080 - nh)//2))
        canvas.paste(mark, (0,0), mark)
        canvas.save(f'final/jpa-{os.path.splitext(name)[0]}.png')
    except Exception as e:
        log.write(f"{name} -> {e}\n")

log.close()
