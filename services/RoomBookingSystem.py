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
            smtp_password = "your passsword(secret)"

            subject = "Подтверждение бронирования комнаты"
            body = f"""
            Здравствуйте!

            Ваша бронь подтверждена:
            🏢 Комната: {room_name}
            📅 Дата и время: с {start_time} по {end_time}
            
            С уважением,
            Администратор
            Матробиён  Насим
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
            print(f"Ошибка отправки email: {e}")
    
            return False


    def send_sms_notification(self, phone, room_name, start_time, end_time):
        print(f"SMS отправлено на {phone}: Бронь {room_name} с {start_time} по {end_time}")
        return True

    def get_current_booking_info(self, room_id):
        """Информация дар бораи комната мегирад"""
        with sqlite3.connect(self.db_name) as conn:
            cursor = conn.cursor()
            cursor.execute(""" SELECT u.user_name, u.email, u.phone, r.booked_from, r.booked_to 
                FROM rooms r
                LEFT JOIN users u ON r.id = u.id 
                WHERE r.id = ? AND r.booked = 1
            """, (room_id,))
            return cursor.fetchone()
    
    def book_room_with_notifications(self, room_id, start_time, end_time, user_name):
        """Бронирует комнату с отправкой уведомлений"""
        
        can_book, message = self.can_book_room(room_id, start_time, end_time)
        
        if not can_book:
            booking_info = self.get_current_booking_info(room_id)
            if booking_info:
                user_name, email, phone, booked_from, booked_to = booking_info
                return False, f"Комната занята пользователем {user_name} до {booked_to}"
            else:
                return False, message
        
        # Бронируем комнату
        with sqlite3.connect(self.db_name) as conn:
            cursor = conn.cursor()
            
            try:
                cursor.execute("""
                    UPDATE rooms 
                    SET booked = 1, booked_from = ?, booked_to = ?
                    WHERE id = ?
                """, (start_time, end_time, room_id))
                
                # Получаем название комнаты для уведомления
                cursor.execute("SELECT room_name FROM rooms WHERE id = ?", (room_id,))
                room_name = cursor.fetchone()[0]
                
                # Получаем контакты пользователя
                cursor.execute("SELECT email, phone FROM users WHERE name = ?", (user_name,))
                user_info = cursor.fetchone()
                
                conn.commit()
                
                # Отправляем уведомления
                if user_info:
                    email, phone = user_info
                    
                    if email:
                        self.send_email_notification(email, room_name, start_time, end_time)
                    
                    if phone:
                        self.send_sms_notification(phone, room_name, start_time, end_time)
                
                return True, f"Комната {room_name} успешно забронирована! Уведомления отправлены."
                
            except sqlite3.Error as e:
                conn.rollback()
                return False, f"Ошибка базы данных: {e}"
