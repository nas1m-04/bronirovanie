import sqlite3


db = sqlite3.connect('apartments.db')

db.cursor().execute(""" CREATE TABLE IF NOT EXISTS  rooms (

    id INTEGER PRIMARY KEY AUTOINCREMENT,
    room_name Text,
    booked INTEGER DEFAULT 0,
    booked_from datetime,
    booked_to datetime
)
"""
)
rooms = [("room_1",), ("room_2",), ("room_3",), ("room_4",), ("room_5",)]
db.cursor().executemany("INSERT INTO rooms (room_name) VALUES(?)",rooms)






db.commit()
db.close()