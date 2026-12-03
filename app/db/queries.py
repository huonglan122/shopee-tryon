import sqlite3

def _conn():
    c = sqlite3.connect("data/shop.db")
    c.row_factory = sqlite3.Row
    return c

def get_product(product_id: int):
    with _conn() as c:
        row = c.execute("SELECT * FROM products WHERE product_id = ?", (product_id,)).fetchone()
    return dict(row) if row else None

def get_variants(product_id: int):
    with _conn() as c:
        rows = c.execute("SELECT * FROM product_variants WHERE product_id = ?", (product_id,)).fetchall()
    return [dict(r) for r in rows]

def search_products(keyword: str, limit: int = 20):
    with _conn() as c:
        rows = c.execute("SELECT * FROM products WHERE name LIKE ? LIMIT ?",
                         (f"%{keyword}%", limit)).fetchall()
    return [dict(r) for r in rows]