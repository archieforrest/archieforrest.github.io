"""Prepare a photo for the site the standard way.

python3 process_photo.py <input> <output.jpg> [max_px]
- fixes phone rotation, strips EXIF (location data), flattens PNG transparency onto white
- longest side 2000 px by default (use 2400 for detailed drawings/graphics)
- progressive JPEG, quality 82
"""
import sys
from PIL import Image, ImageOps
src, dst = sys.argv[1], sys.argv[2]
size = int(sys.argv[3]) if len(sys.argv) > 3 else 2000
im = ImageOps.exif_transpose(Image.open(src))
if im.mode in ("RGBA", "LA", "P"):
    im = im.convert("RGBA"); bg = Image.new("RGB", im.size, "white"); bg.paste(im, mask=im.split()[3]); im = bg
im = im.convert("RGB"); im.thumbnail((size, size))
im.save(dst, "JPEG", quality=82, progressive=True, optimize=True)
print(dst, im.size)
