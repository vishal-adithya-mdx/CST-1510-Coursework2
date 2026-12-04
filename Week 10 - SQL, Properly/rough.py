import sqlite3

con = sqlite3.connect("network2.db")
cur = con.cursor()
cur.execute("""

create table if not exists student(
    id integer primary key unique,
    name text,
    course text,
    mark integer
)

""")


std = [(1,"Alan","IT",100),(2,"Aahil","AI & DS",9)]

cur.executemany("""
insert into student(id,name,course,mark) values (?,?,?,?)


""",std)

cur.execute("select * from student").fetchall()
