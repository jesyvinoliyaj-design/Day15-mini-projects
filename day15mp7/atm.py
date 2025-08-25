import re
import logging

# ---------- Logging Setup ----------
logging.basicConfig(filename="errors.log",
                    level=logging.ERROR,
                    format="%(asctime)s - %(levelname)s - %(message)s")

# ---------- Custom Exception ----------
class InsufficientFundsError(Exception):
    pass

# ---------- Utility Function ----------
def parse_amount(prompt: str) -> float:
    """
    Read an amount from input and parse strictly.
    Accepts: 1050, 1050.00, 1,050, ₹1050
    """
    raw = input(prompt).strip()

    # Remove formatting noise: commas, rupee symbol, spaces
    cleaned = raw.replace(",", "").replace("₹", "").strip()

    # Strict number check
    if not re.fullmatch(r"-?\d+(\.\d{1,2})?", cleaned):
        logging.error(f"Invalid amount format: {raw!r} (cleaned: {cleaned!r})")
        raise ValueError("Invalid amount format. Example: 1050 or 1050.00")

    return round(float(cleaned), 2)

# ---------- ATM Class ----------
class ATM:
    def __init__(self, balance=1000):
        assert balance >= 0, "Initial balance must be positive"
        self.balance = float(balance)

    def deposit(self, amount: float):
        try:
            assert amount > 0, "Deposit amount must be positive"
            self.balance += amount
            print(f"✅ Deposited ₹{amount}. New Balance: ₹{self.balance}")
        except AssertionError as e:
            logging.error(str(e))
            print("❌", e)

    def withdraw(self, amount: float):
        try:
            assert amount > 0, "Withdrawal amount must be positive"
            if amount > self.balance:
                raise InsufficientFundsError("❌ Insufficient funds.")
            self.balance -= amount
            print(f"✅ Withdrawn ₹{amount}. Remaining Balance: ₹{self.balance}")
        except (AssertionError, InsufficientFundsError) as e:
            logging.error(str(e))
            print("❌", e)

    def check_balance(self):
        print(f"💰 Current Balance: ₹{self.balance}")

# ---------- Main Program ----------
if __name__ == "__main__":
    atm = ATM(5000)

    while True:
        print("\n===== ATM MENU =====")
        print("1. Deposit")
        print("2. Withdraw")
        print("3. Check Balance")
        print("4. Exit")

        choice = input("Enter choice: ")

        try:
            if choice == "1":
                amt = parse_amount("Enter deposit amount: ")
                atm.deposit(amt)

            elif choice == "2":
                amt = parse_amount("Enter withdrawal amount: ")
                atm.withdraw(amt)

            elif choice == "3":
                atm.check_balance()

            elif choice == "4":
                print("👋 Thank you for using ATM. Goodbye!")
                break

            else:
                raise ValueError("Invalid menu option")

        except ValueError as e:
            logging.error(str(e))
            print("❌", e)

        finally:
            print("✅ Operation completed.\n")
