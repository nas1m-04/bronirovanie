"""
Системаи бронкунии хонаҳо - CLI интерфейс
Room Booking System - CLI Interface
"""

import argparse
import sys
from datetime import datetime, timedelta
from services.RoomBookingSystem import RoomBookingSystem
from services.RoomCheckedBookingSystem import RoomCheckedBookingSystem

class BookingCLI:
    def __init__(self):
        self.booking_system = RoomBookingSystem()
        self.check_system = RoomCheckedBookingSystem()
    
    def display_menu(self):
        """Менюи асосиро нишон медиҳад"""
        print("\n" + "="*50)
        print("🏢 СИСТЕМАИ БРОНКУНИИ ХОНАҲО")
        print("="*50)
        print("1. 👀 Дидани хонаҳои дастрас")
        print("2. 📅 Бронкунии хона")
        print("3. ❌ Бекор кардани брон")
        print("4. 📋 Дидани бронҳои ҳозира")
        print("5. 👤 Дидани истифодабарандагони система")
        print("6. 📧 Фиристодани паём (тест)")
        print("7. ❌ Баромадан")
        print("="*50)
    
    def show_available_rooms(self):
        """Хонаҳои дастрасро нишон медиҳад - истифодаи сервис"""
        try:
            rooms = self.booking_system.get_all_rooms()
            
            if not rooms:
                print("❌ Хонаҳо ёфт нашуд!")
                return
            
            print("\n📋 Рӯйхати хонаҳо:")
            print("-" * 60)
            print(f"{'ID':<3} {'Номи хона':<15} {'Ҳолат':<10} {'Аз':<20} {'То':<20}")
            print("-" * 60)
            
            for room in rooms:
                room_id, room_name, booked, booked_from, booked_to = room
                status = "🔴 Броншуда" if booked else "🟢 Дастрас"
                from_time = str(booked_from) if booked_from else "-"
                to_time = str(booked_to) if booked_to else "-"
                
                print(f"{room_id:<3} {room_name:<15} {status:<10} {from_time:<20} {to_time:<20}")
                
        except Exception as e:
            print(f"❌ Хато: {e}")
    
    def book_room(self):
        """Хонаро брон мекунад - истифодаи сервис"""
        try:
            # Дидани хонаҳои дастрас
            self.show_available_rooms()
            
            # Дархости маълумот
            room_id = input("\n🎯 ID-и хонаро ворид кунед: ")
            if not room_id.isdigit():
                print("❌ ID бояд рақам бошад!")
                return
            
            room_id = int(room_id)
            
            # Санҷидани дастрасии хона бо сервис
            can_book, message = self.check_system.can_book_room(room_id, "2024-01-01 00:00", "2024-01-01 23:59")
            if not can_book:
                print(f"❌ {message}")
                return
            
            # Дархости вақт
            print("\n📅 Вақти бронкуниро ворид кунед:")
            start_time = input("Аз (YYYY-MM-DD HH:MM): ")
            end_time = input("То (YYYY-MM-DD HH:MM): ")
            
            # Дархости номи истифодабаранда
            user_name = input("👤 Номи истифодабаранда: ")
            
            # Бронкуни бо сервис
            success, message = self.booking_system.book_room_with_notifications(
                room_id, start_time, end_time, user_name
            )
            
            if success:
                print(f"✅ {message}")
            else:
                print(f"❌ {message}")
                
        except Exception as e:
            print(f"❌ Хато: {e}")
    
    def cancel_booking(self):
        """Бронро бекор мекунад - истифодаи сервис"""
        try:
            self.show_available_rooms()
            
            room_id = input("\n🎯 ID-и хонаи броншударо ворид кунед: ")
            if not room_id.isdigit():
                print("❌ ID бояд рақам бошад!")
                return
            
            room_id = int(room_id)
            
            # Бекор кардани брон бо сервис
            success, message = self.booking_system.cancel_booking(room_id)
            
            if success:
                print(f"✅ {message}")
            else:
                print(f"❌ {message}")
                    
        except Exception as e:
            print(f"❌ Хато: {e}")
    
    def show_current_bookings(self):
        """Бронҳои ҳозираро нишон медиҳад - истифодаи сервис"""
        try:
            bookings = self.booking_system.get_current_bookings()
            
            if not bookings:
                print("\n📋 Ҳоло бронҳо нестанд")
                return
            
            print("\n📋 Бронҳои ҳозира:")
            print("-" * 70)
            print(f"{'ID':<3} {'Номи хона':<15} {'Аз':<20} {'То':<20} {'Истифодабаранда':<20}")
            print("-" * 70)
            
            for booking in bookings:
                room_id, room_name, booked_from, booked_to, user_name = booking
                user_name = user_name if user_name else "Номаълум"
                print(f"{room_id:<3} {room_name:<15} {str(booked_from):<20} {str(booked_to):<20} {user_name:<20}")
                    
        except Exception as e:
            print(f"❌ Хато: {e}")
    
    def show_users(self):
        """Истифодабарандагони системаро нишон медиҳад - истифодаи сервис"""
        try:
            users = self.booking_system.get_all_users()
            
            if not users:
                print("❌ Истифодабарандагон ёфт нашуд!")
                return
            
            print("\n👥 Истифодабарандагони система:")
            print("-" * 80)
            print(f"{'ID':<3} {'Ном':<25} {'Email':<30} {'Телефон':<15}")
            print("-" * 80)
            
            for user in users:
                user_id, user_name, email, phone = user
                print(f"{user_id:<3} {user_name:<25} {email:<30} {phone:<15}")
                    
        except Exception as e:
            print(f"❌ Хато: {e}")
    
    def send_message(self):
        """Паёми email мефиристад - истифодаи сервис"""
        try:
            email = input("📧 Email-ро ворид кунед: ")
            room_name =self.room_id

          
            # subject = input("📝 Мавзӯъ: ")
            # message = input("💬 Матн: ")
            
            # Истифодаи функсияи сервис
            success = self.booking_system.send_email_notification(
                email, "room1", "ҳозира", "пас аз 1 соат"
            )
            
            if success:
                print("✅ Паём фиристода шуд!")
            else:
                print("❌ Хато дар фиристодани паём!")
                
        except Exception as e:
            print(f"❌ Хато: {e}")
    
    def run(self):
        """CLI-ро иҷро мекунад"""
        print("🎉 Хуш омадед ба системаи бронкунии хонаҳо!")
        
        while True:
            self.display_menu()
            choice = input("\n🎯 Интихоби худро ворид кунед (1-7): ")
            
            if choice == '1':
                self.show_available_rooms()
            elif choice == '2':
                self.book_room()
            elif choice == '3':
                self.cancel_booking()
            elif choice == '4':
                self.show_current_bookings()
            elif choice == '5':
                self.show_users()
            elif choice == '6':
                self.send_message()
            elif choice == '7':
                print("👋 Хайр!")
                break
            else:
                print("❌ Интихоби нодуруст! Лутфан 1-7 ворид кунед.")
            
            input("\n⏸️ Барои давом додан Enter-ро пахш кунед...")

def main():
    """Функсияи асосӣ"""
    parser = argparse.ArgumentParser(
        description="Системаи бронкунии хонаҳо - CLI интерфейс",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Намунаҳои истифода:
  python main.py                    # Интерфейси интерактивӣ
  python main.py --help            # Кӯмак
        """
    )
    
    args = parser.parse_args()
    
    # Оғози система
    cli = BookingCLI()
    cli.run()

if __name__ == "__main__":
    main()






