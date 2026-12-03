import os
from PIL import Image

for f in sorted(os.listdir("data/garments")):
    if f.lower().endswith((".jpg", ".png")):
        w, h = Image.open(f"data/garments/{f}").size
        print(f, f"{w}x{h}")