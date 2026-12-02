import sqlite3, sys
db = sqlite3.connect(r"build/Tupa Healthcare Training Pack/Databases/tupa.sqlite")
def q(sql, n=40):
    cur = db.execute(sql); cols = [c[0] for c in cur.description]
    print("\n>>", sql[:150]); print(" | ".join(cols))
    for r in cur.fetchmany(n): print(" | ".join(str(x) for x in r))
for s in sys.argv[1:]: q(s)
