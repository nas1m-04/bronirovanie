import sqlite3
import smtplib
from email.mime.text import MIMEText

class RoomBookingSystem:
    def __init__(self, db_name='apartments.db'):
        self.db_name = db_name
    
    def send_email_notification(self, email, room_name, start_time, end_time):
      
        try:
            smtp_server="smtp.gmail.com"
            smtp_port = 587
            smtp_username = "nasimisaodatsho@gmail.com"
            smtp_password = "mvuccxwtfvqdumnx"

            subject = "Тасдиқи бронкунии хона"
            body = f"""
            Салом!

            Брони шумо тасдиқ карда шуд:
            🏢 Хона: {room_name}
            📅 Сана ва вақт: аз {start_time} то {end_time}
            
            Бо эҳтиром,
            Администратор
            Матробиён Насим
            """
            msg = MIMEText(body)
            msg['Subject'] = subject
            msg['From'] = smtp_username
            msg['To'] = email

            with smtplib.SMTP(smtp_server, smtp_port) as server:
                server.starttls()
                server.login(smtp_username, smtp_password)
                server.send_message(msg)
          
            return True
        except Exception as e:
            print(f"Хато дар фиристодани email: {e}")
    
            return False


    def send_sms_notification(self, phone, room_name, start_time, end_time):
        
        print(f"SMS ба {phone} фиристода шуд: Брон {room_name} аз {start_time} то {end_time}")
        return True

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

    def get_current_booking_info(self, room_id):
        """Маълумот дар бораи хона мегирад"""
        with sqlite3.connect(self.db_name) as conn:
            cursor = conn.cursor()
            cursor.execute(""" SELECT u.user_name, u.email, u.phone, r.booked_from, r.booked_to 
                FROM rooms r
                LEFT JOIN users u ON r.booked_user_id = u.id 
                WHERE r.id = ? AND r.booked = 1
            """, (room_id,))
            return cursor.fetchone()
    
    def book_room_with_notifications(self, room_id, start_time, end_time, user_name):
        """Хонаро брон мекунад бо фиристодани уведомления"""
        
        can_book, message = self.can_book_room(room_id, start_time, end_time)
        
        if not can_book:
            booking_info = self.get_current_booking_info(room_id)
            if booking_info:
                user_name, email, phone, booked_from, booked_to = booking_info
                return False, f"Хона аз истифодабаранда {user_name} то {booked_to} броншуда аст"
            else:
                return False, message
        
        # Хонаро брон мекунем
        with sqlite3.connect(self.db_name) as conn:
            cursor = conn.cursor()
            
            try:
                cursor.execute("""
                    UPDATE rooms 
                    SET booked = 1, booked_from = ?, booked_to = ?
                    WHERE id = ?
                """, (start_time, end_time, room_id))
                
                # Номи хонаро барои уведомления мегирем
                cursor.execute("SELECT room_name FROM rooms WHERE id = ?", (room_id,))
                room_name = cursor.fetchone()[0]
                
                # Истифодабарандаро мегирем ё месозем
                cursor.execute("SELECT id, email, phone FROM users WHERE user_name = ?", (user_name,))
                user_info = cursor.fetchone()

                emailInput = input("Email -ро ворид кунед: ")
                
                if user_info:
                    user_id, email, phone = user_info
                else:
                    # Истифодабарандаи навро месозем
                    cursor.execute("INSERT INTO users (user_name) VALUES (?)", (user_name,))
                    user_id = cursor.lastrowid
                    email, phone = emailInput, None
                
                # booked_user_id-ро нав мекунем
                cursor.execute("""
                    UPDATE rooms 
                    SET booked_user_id = ?
                    WHERE id = ?
                """, (user_id, room_id))
                
                conn.commit()
                
                # Уведомления мефиристем
                if email:
                    self.send_email_notification(email, room_name, start_time, end_time)
                
                if phone:
                    self.send_sms_notification(phone, room_name, start_time, end_time)
                
                return True, f"Хонаи {room_name} бо муваффақият брон карда шуд! Уведомления фиристода шуданд."
                
            except sqlite3.Error as e:
                conn.rollback()
                return False, f"Хатои базаи маълумот: {e}"
    
    def get_all_rooms(self):
        """Ҳамаи хонаҳоро мегирад"""
        try:
            with sqlite3.connect(self.db_name) as conn:
                cursor = conn.cursor()
                cursor.execute("""
                    SELECT id, room_name, booked, booked_from, booked_to 
                    FROM rooms 
                    ORDER BY id
                """)
                return cursor.fetchall()
        except Exception as e:
            print(f"Хато дар гирифтани хонаҳо: {e}")
            return []
    
    def get_all_users(self):
        """Ҳамаи истифодабарандагонро мегирад"""
        try:
            with sqlite3.connect(self.db_name) as conn:
                cursor = conn.cursor()
                cursor.execute("SELECT id, user_name, email, phone FROM users ORDER BY id")
                return cursor.fetchall()
        except Exception as e:
            print(f"Хато дар гирифтани истифодабарандагон: {e}")
            return []
    
    def get_current_bookings(self):
        """Бронҳои ҳозираро мегирад"""
        try:
            with sqlite3.connect(self.db_name) as conn:
                cursor = conn.cursor()
                cursor.execute("""
                    SELECT r.id, r.room_name, r.booked_from, r.booked_to, u.user_name
                    FROM rooms r
                    LEFT JOIN users u ON r.booked_user_id = u.id
                    WHERE r.booked = 1
                    ORDER BY r.booked_from
                """)
                return cursor.fetchall()
        except Exception as e:
            print(f"Хато дар гирифтани бронҳо: {e}")
            return []
    
    def cancel_booking(self, room_id):
        """Бронро бекор мекунад"""
        try:
            with sqlite3.connect(self.db_name) as conn:
                cursor = conn.cursor()
                cursor.execute("""
                    UPDATE rooms 
                    SET booked = 0, booked_from = NULL, booked_to = NULL, booked_user_id = NULL
                    WHERE id = ? AND booked = 1
                """, (room_id,))
                
                if cursor.rowcount > 0:
                    conn.commit()
                    return True, "Брон бекор карда шуд!"
                else:
                    return False, "Хонаи броншуда ёфт нашуд!"
                    
        except Exception as e:
            return False, f"Хато: {e}"
