import sqlite3
p = r'D:\\soft\\labor\\coal_mine_labor\\db.sqlite3'
conn = sqlite3.connect(p)
cur = conn.cursor()
cur.execute("INSERT INTO django_migrations(app,name,applied) VALUES(?,?,datetime('now'))", ('base','0001_initial'))
conn.commit()
conn.close()
print('inserted')
