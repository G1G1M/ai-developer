import sqlite3

db = sqlite3.connect(":memory:")
db.execute("CREATE TABLE study (day TEXT, hours INTEGER)")
db.execute("INSERT INTO study VALUES ('Mon', 2), ('Tue', 3), ('Wed', 4)")

for row in db.execute("SELECT day, hours FROM study WHERE hours >= 3"):
    print(row)
