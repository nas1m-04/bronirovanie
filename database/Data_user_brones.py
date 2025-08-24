import sqlite3


db = sqlite3.connect('apartments.db')

db.cursor().execute(""" CREATE TABLE IF NOT EXISTS  rooms (

    id INTEGER PRIMARY KEY AUTOINCREMENT,
    room_name Text,
    booked INTEGER DEFAULT 0,
    booked_from datetime,
    booked_to datetime,
    booked_user_id INTEGER
)
"""
)
rooms = [("room_1",), ("room_2",), ("room_3",), ("room_4",), ("room_5",)]
db.cursor().executemany("INSERT INTO rooms (room_name) VALUES(?)",rooms)

db.cursor().execute("""CREATE TABLE IF NOT EXISTS users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_name TEXT,
    email TEXT,
    phone TEXT
)
""")

# Истифодабарандагони намунаро илова мекунем
users = [
    ("Матробиён Насим", "matorbiyon@gmail.com", "+992 501602604"),
    ("Одинаев Расул", "odinaev@gmail.com", "+992 935329897"),
    ("Гулбоев Бахтиёт", "gulboev@gmail.com", "+992 9501916001")
]
db.cursor().executemany("INSERT INTO users (user_name, email, phone) VALUES (?, ?, ?)", users)

db.commit()
db.close()