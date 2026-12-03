import sqlite3, re, collections

c = sqlite3.connect("data/shop.db")
rows = c.execute("""SELECT product_id, name, base_colour FROM products
                    WHERE article_type='Tshirts' AND gender IN ('Men','Women')""").fetchall()

groups = collections.defaultdict(list)
for pid, name, col in rows:
    key = re.sub(re.escape(col), "", name, flags=re.I)
    key = re.sub(r"\s+", " ", key).strip().lower()
    groups[key].append((pid, col))

cand = {k: v for k, v in groups.items() if len({col for _, col in v}) >= 2}
print("Số nhóm có từ 2 màu trở lên:", len(cand))
for k, v in list(cand.items())[:20]:
    print(k, "->", v)