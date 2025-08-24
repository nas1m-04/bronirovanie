import sqlite3

class RoomCheckedBookingSystem:
    def __init__(self, db_name='apartments.db'):
        self.db_name = db_name
    
    def check_room_availability(self, room_id, start_time, end_time):
        """Санҷидани дастрасии хона"""
        try:
            with sqlite3.connect(self.db_name) as conn:
                cursor = conn.cursor()
                cursor.execute("""
                    SELECT * FROM rooms 
                    WHERE id = ? AND (booked = 0 
                    OR (booked = 1 AND NOT (booked_from <= ? AND booked_to >= ?)))
                """, (room_id, end_time, start_time))
                
                result = cursor.fetchone()
                return result is not None
        except Exception as e:
            print(f"Хато дар санҷидани дастрасии хона: {e}")
            return False
    
    def can_book_room(self, room_id, start_time, end_time):
        """Санҷидани имконияти бронкунии хона"""
        try:
            with sqlite3.connect(self.db_name) as conn:
                cursor = conn.cursor()
                cursor.execute("""
                    SELECT booked, booked_from, booked_to 
                    FROM rooms 
                    WHERE id = ?
                """, (room_id,))
                
                result = cursor.fetchone()
                if not result:
                    return False, "Хонаи чунин ID вуҷуд надорад"
                
                booked, booked_from, booked_to = result
                
                if not booked:
                    return True, "Хона дастрас аст"
                
                # Санҷидани тақозии вақт
                if booked_from and booked_to:
                    if start_time >= booked_to or end_time <= booked_from:
                        return True, "Хона дар ин вақт дастрас аст"
                    else:
                        return False, f"Хона аз {booked_from} то {booked_to} броншуда аст"
                
                return False, "Хона броншуда аст"
                
        except Exception as e:
            return False, f"Хато: {e}" 
