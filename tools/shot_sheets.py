#!/usr/bin/env python3
"""화면 컷 모음판: 폴더의 png 를 한 장에 12컷씩(4×3) 붙여 sheet_1.jpg… 로 저장, 컷 이름을 위에 적는다.
사용: python3 tools/shot_sheets.py <컷 폴더> [출력 폴더]   (Pillow 필요)"""
import glob, os, sys
from PIL import Image, ImageDraw, ImageFont

src = sys.argv[1]; out = sys.argv[2] if len(sys.argv) > 2 else src
W, H, PAD, LAB, COLS, ROWS = 420, 611, 10, 26, 4, 3
try:
    font = ImageFont.truetype('/System/Library/Fonts/Helvetica.ttc', 17)
except OSError:
    font = ImageFont.load_default()
files = sorted(glob.glob(os.path.join(src, '*.png')))
for old in glob.glob(os.path.join(out, 'sheet_*.jpg')):
    os.remove(old)
per = COLS * ROWS
for n in range(0, len(files), per):
    grp = files[n:n + per]
    rows = (len(grp) + COLS - 1) // COLS
    sh = Image.new('RGB', (COLS * (W + PAD) + PAD, rows * (H + LAB + PAD) + PAD), 'white')
    d = ImageDraw.Draw(sh)
    for i, f in enumerate(grp):
        x = PAD + (i % COLS) * (W + PAD); y = PAD + (i // COLS) * (H + LAB + PAD)
        d.text((x + 2, y + 3), os.path.basename(f)[:-4], fill='black', font=font)
        sh.paste(Image.open(f).convert('RGB').resize((W, H)), (x, y + LAB))
        d.rectangle((x - 1, y + LAB - 1, x + W, y + LAB + H), outline='#bbbbbb')
    sh.save(os.path.join(out, f'sheet_{n // per + 1}.jpg'), quality=82)
print(len(files), '컷 →', (len(files) + per - 1) // per, '장')
