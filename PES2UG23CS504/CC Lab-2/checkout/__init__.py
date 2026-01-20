from database import get_db

def checkout_logic():
    db = get_db()
    db.row_factory = None

    events = db.execute("SELECT fee FROM events").fetchall()

    # Uncomment this line only for SS2 crash screenshot
    # 1 / 0

    # ✅ Optimized version (for SS5)
    total = 0
    for e in events:
        total += e[0]
    return total
