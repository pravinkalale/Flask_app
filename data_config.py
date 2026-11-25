import sqlite3 as sq
con=sq.connect("flask.db")
cur=con.cursor()
# cur.execute("CREATE TABLE register(id  INTEGER PRIMARY KEY AUTOINCREMENT, name varchar(20), email varchar(15), password varchar(10), contact varchar(20))")

cur.execute("Insert into register(name,email,password,contact) values(?,?,?,?)",["Pravin","pk@gmail.com","1234","9960354822"])

con.commit()
con.close()