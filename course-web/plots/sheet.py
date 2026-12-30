"""한 회차의 graph-*.png 를 한 장에 모은다:  python plots/sheet.py weekNN 저장할.png"""
import sys
from pathlib import Path

from PIL import Image

files = sorted((Path(__file__).resolve().parent.parent / sys.argv[1]).glob("graph-*.png"))
W, cols, tops = 900, ([], []), [0, 0]
for f in files:
    im = Image.open(f).convert("RGB")
    im = im.resize((W, im.height * W // im.width))
    k = tops.index(min(tops))
    cols[k].append((im, tops[k]))
    tops[k] += im.height + 12
sheet = Image.new("RGB", (2 * W + 12, max(tops)), "gray")
for k, col in enumerate(cols):
    for im, y in col:
        sheet.paste(im, (k * (W + 12), y))
sheet.save(sys.argv[2])
print(len(files), "장")
