import os, sqlite3, random
import pandas as pd

random.seed(42)                                  # cố định để lặp lại được
os.makedirs("data", exist_ok=True)
df = pd.read_csv("data/raw/styles.csv", on_bad_lines="skip").dropna(
    subset=["articleType", "baseColour", "gender"])

# Các loại dùng cho đề tài (sửa theo kết quả Bước 3)
KEEP = ["Tshirts", "Jeans", "Shorts", "Skirts", "Belts", "Watches", "Handbags", "Caps"]
df = df[df["articleType"].isin(KEEP)]

# Chỉ giữ dòng có file ảnh thật
df = df[df["id"].apply(lambda i: os.path.exists(f"data/raw/images/{i}.jpg"))]

conn = sqlite3.connect("data/shop.db")
conn.executescript("""
DROP TABLE IF EXISTS products;
DROP TABLE IF EXISTS product_variants;
CREATE TABLE products (
    product_id INTEGER PRIMARY KEY,
    name TEXT, gender TEXT, master_category TEXT, sub_category TEXT,
    article_type TEXT, base_colour TEXT, season TEXT, usage TEXT,
    price INTEGER,                 -- MÔ PHỎNG
    image_path TEXT
);
CREATE TABLE product_variants (
    variant_id TEXT PRIMARY KEY,
    product_id INTEGER, color TEXT, size TEXT,
    stock INTEGER,                 -- MÔ PHỎNG
    FOREIGN KEY (product_id) REFERENCES products(product_id)
);
""")

PRICE = {"Tshirts": (99, 249), "Jeans": (249, 599), "Shorts": (129, 299),
         "Skirts": (159, 349), "Belts": (69, 199), "Watches": (199, 899),
         "Handbags": (199, 699), "Caps": (59, 149)}

for _, r in df.iterrows():
    lo, hi = PRICE[r["articleType"]]
    price = random.randint(lo, hi) * 1000
    conn.execute("INSERT INTO products VALUES (?,?,?,?,?,?,?,?,?,?,?)", (
        int(r["id"]), r["productDisplayName"], r["gender"], r["masterCategory"],
        r["subCategory"], r["articleType"], r["baseColour"], r.get("season"),
        r.get("usage"), price, f"data/raw/images/{int(r['id'])}.jpg"))
    sizes = ["S", "M", "L", "XL"] if r["articleType"] in ("Tshirts", "Jeans", "Shorts", "Skirts") else ["FREE"]
    for s in sizes:
        conn.execute("INSERT INTO product_variants VALUES (?,?,?,?,?)",
                     (f"{int(r['id'])}-{s}", int(r["id"]), r["baseColour"], s, random.randint(0, 30)))

conn.commit()
print("Số sản phẩm:", conn.execute("SELECT COUNT(*) FROM products").fetchone()[0])
conn.close()