"""Rebuild the MTN Project graphics.

Run from this folder:  python3 render.py
Needs: pip install playwright pillow  (then: playwright install chromium)

Each script writes an HTML file (g1.html ...); this renders them at 2400x1600
and saves JPGs straight into images/mtn-project-app-redesign/.
"""
import subprocess, pathlib
from playwright.sync_api import sync_playwright
from PIL import Image

here = pathlib.Path(__file__).parent
out = here.parent.parent / "images" / "mtn-project-app-redesign"
for script in ["make.py", "tl.py", "pers.py", "comp.py"]:
    subprocess.run(["python3", script], cwd=here, check=True)

# which HTML becomes which image on the page
targets = {"g1": "5", "g2": "6", "g3": "7", "g4": "4", "g5": "8", "g6": "9"}
with sync_playwright() as p:
    b = p.chromium.launch()
    pg = b.new_page(viewport={"width": 1200, "height": 800}, device_scale_factor=2)
    for g, n in targets.items():
        pg.goto((here / f"{g}.html").resolve().as_uri()); pg.wait_for_timeout(300)
        png = here / f"{g}.png"; pg.screenshot(path=str(png))
        Image.open(png).convert("RGB").save(out / f"{n}.jpg", "JPEG", quality=88, progressive=True, optimize=True)
        print(f"{g}.html -> images/mtn-project-app-redesign/{n}.jpg")
    b.close()
