import sqlite3
class RoomCheckedBookingSystem:
    def __init__(self, db_name='database.db') :
        self.db_name=db_name
    
    def check_room_availability(self, room_id, start_time, end_time):
        conn = sqlite3.connect(self.db_name)
        cursor = conn.cursor()
        cursor.execute("""SELECT * rooms WHERE booked = 0 
        OR 
        (booked=1 AND NOT (booked_from<=? AND booked_to >= ?))  """, (end_time, start_time)) 
