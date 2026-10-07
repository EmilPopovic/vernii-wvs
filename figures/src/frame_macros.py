# Draw the macro outlines into the layout plot at their GDS positions
import sys

from PIL import Image, ImageDraw

src, macros, out = sys.argv[1], sys.argv[2], sys.argv[3]
X0, X1 = -10.0, 2110.0  # um covered by the image, same in x and y
WIDTH = 5               # px

im = Image.open(src).convert("RGB")
n = im.size[0]
scale = n / (X1 - X0)
draw = ImageDraw.Draw(im)
for line in open(macros):
    if not line.startswith("MACRO"):
        continue
    left, bottom, right, top = map(float, line.split()[1:5])
    box = [(left - X0) * scale, n - (top - X0) * scale,
           (right - X0) * scale, n - (bottom - X0) * scale]
    draw.rectangle(box, outline=(0, 0, 0), width=WIDTH)
im.save(out, optimize=True)
