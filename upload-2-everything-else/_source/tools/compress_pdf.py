"""Shrink a huge PDF (e.g. an InDesign/Illustrator export) for the web.

python3 compress_pdf.py <input.pdf> <output.pdf> [dpi]
Rasterizes each page at 200 dpi (default) and rebuilds the PDF.
Text stays sharp to read but is no longer selectable.
Needs: poppler (pdftoppm) and  pip install img2pdf
GitHub limits: 25 MB per file through the website, 100 MB hard limit.
"""
import sys, subprocess, tempfile, glob, os, img2pdf
src, dst = sys.argv[1], sys.argv[2]
dpi = sys.argv[3] if len(sys.argv) > 3 else "200"
with tempfile.TemporaryDirectory() as t:
    subprocess.run(["pdftoppm", "-r", dpi, "-jpeg", "-jpegopt", "quality=85", src, f"{t}/p"], check=True)
    pages = sorted(glob.glob(f"{t}/p-*.jpg"))
    open(dst, "wb").write(img2pdf.convert(pages))
print(dst, round(os.path.getsize(dst) / 1e6, 1), "MB")
