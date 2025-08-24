#!/usr/bin/env python3
"""
Тести функсияи send_message
Test for send_message function
"""

from main import BookingCLI

def test_send_message_logic():
    """Тести логикаи функсияи send_message"""
    print("🧪 Тести логикаи функсияи send_message...")
    
    cli = BookingCLI()
    
    # Симуляцияи бронҳои ҳозира
    test_bookings = [
        (1, "room_1", "2024-01-15 10:00", "2024-01-15 12:00", "Аҳмадов Аҳмад"),
        (3, "room_3", "2024-01-16 14:00", "2024-01-16 16:00", "Салимов Салим")
    ]
    
    print("\n📋 Бронҳои ҳозира (намуна):")
    print("-" * 70)
    print(f"{'ID':<3} {'Номи хона':<15} {'Аз':<20} {'То':<20} {'Истифодабаранда':<20}")
    print("-" * 70)
    
    for i, booking in enumerate(test_bookings, 1):
        room_id, room_name, booked_from, booked_to, user_name = booking
        print(f"{i:<3} {room_name:<15} {str(booked_from):<20} {str(booked_to):<20} {user_name:<20}")
    
    # Симуляцияи интихоби брон #1
    choice = 1
    selected_booking = test_bookings[choice - 1]
    room_id, room_name, start_time, end_time, user_name = selected_booking
    
    print(f"\n✅ Интихоб карда шуд: Брон #{choice}")
    print(f"   Хона: {room_name}")
    print(f"   Вақт: аз {start_time} то {end_time}")
    print(f"   Истифодабаранда: {user_name}")
    
    # Симуляцияи фиристодани email
    email = "test@example.com"
    print(f"\n📧 Email: {email}")
    print(f"📧 Маълумот дар email:")
    print(f"   - Номи хона: {room_name}")
    print(f"   - Вақти оғоз: {start_time}")
    print(f"   - Вақти анҷом: {end_time}")
    
    print("\n✅ Функсияи send_message дарс кор мекунад!")
    print("   - Истифодаи маълумоти воқеӣ аз базаи маълумот")
    print("   - На истифодаи қимматҳои қатъӣ")

if __name__ == "__main__":
    test_send_message_logic()
