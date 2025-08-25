import datetime

class OverBookingError(Exception):
    """Custom exception for overbooking"""
    pass

rooms_available = {
    "Jesy": 2,
    "Liya": 3,
    "Vino": 1,
    "John Kennedy": 4,
    "Jonathan": 2,
    "Jeyarani": 3,
    "Shiny Musmana": 2,
    "Jeyakumar": 5
}

bookings = []

def validate_date(date_str):
    try:
        booking_date = datetime.datetime.strptime(date_str, "%Y-%m-%d").date()
        assert booking_date >= datetime.date.today(), "Booking date cannot be in the past"
        return booking_date
    except ValueError:
        raise ValueError("❌ Date must be in format YYYY-MM-DD")
    except AssertionError as e:
        raise AssertionError(e)

def book_room(customer, date_str, guests):
    try:
        if customer not in rooms_available:
            raise KeyError(f"❌ Customer {customer} not found")

        booking_date = validate_date(date_str)

        max_capacity = rooms_available[customer] * 2  # 2 guests per room
        if guests > max_capacity:
            raise OverBookingError(f"❌ Overbooking! {customer} has only {rooms_available[customer]} rooms ({max_capacity} guests max).")

        booking = {
            "Customer": customer,
            "Date": booking_date,
            "Guests": guests
        }
        bookings.append(booking)
        print(f"✅ Booking confirmed for {customer} on {booking_date} with {guests} guests.")
    except KeyError as e:
        print(e)
    except ValueError as e:
        print(e)
    except AssertionError as e:
        print(f"❌ {e}")
    except OverBookingError as e:
        print(e)
    finally:
        print(f"📊 Current bookings: {len(bookings)}")

def show_bookings():
    print("\n===== All Bookings =====")
    for b in bookings:
        print(f"{b['Customer']} -> {b['Date']} -> {b['Guests']} guests")

if __name__ == "__main__":
    print("🏨 Welcome to the Hotel Booking System")
    
    # Example bookings
    book_room("Jesy", "2025-08-30", 3)
    book_room("Liya", "2025-08-20", 7)
    book_room("Vino", "2024-12-10", 2)   # Invalid past date
    book_room("John Kennedy", "2025-09-05", 9)  # Overbooking
    book_room("Jonathan", "2025-10-12", 2)

    show_bookings()
    print("\n✅ Program Finished")
