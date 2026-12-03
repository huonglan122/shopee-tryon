import sqlite3
from PIL import Image

conn = sqlite3.connect("data/shop.db")
rows = conn.execute("""
    SELECT product_id, name, image_path FROM products
    WHERE article_type='Tshirts' AND gender IN ('Men','Women') LIMIT 15
""").fetchall()

for pid, name, path in rows:
    w, h = Image.open(path).size
    print(pid, f"{w}x{h}", name[:35])