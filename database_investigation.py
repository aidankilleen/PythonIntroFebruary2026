# database_investigation.py

import sqlite3
filename = "C:\\work\\training\\databases\\userdb.db"

conn = sqlite3.connect(filename)

sql = "SELECT * FROM users"

cursor = conn.execute(sql)
for record in cursor:
    id, name, email, active = record

    print (f"{id:8} {name:20} {email:>20} {("active" if active else "inactive"):>8}")

name = "New user"
email = "new.user@gmail.com"
active = True

sql = f"""INSERT INTO users 
        (name, email, active) 
        VALUES('{name}','{email}','{1 if active else 0}')"""

conn.execute(sql)
conn.commit()

sql = f"""DELETE FROM users WHERE name = 'New user'"""

conn.execute(sql)
conn.commit()

sql = f"""UPDATE users SET name = 'CHANGED' WHERE id = 3"""
conn.execute(sql)
conn.commit()

conn.close()

