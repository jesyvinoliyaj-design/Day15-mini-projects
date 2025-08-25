import logging
from getpass import getpass
from datetime import datetime

# ── Logging setup ──────────────────────────────────────────────────────────────
logging.basicConfig(
    filename="login_errors.log",
    level=logging.INFO,  # INFO so every failed attempt is definitely captured
    format="%(asctime)s - %(levelname)s - %(message)s"
)

# ── Custom exception ───────────────────────────────────────────────────────────
class LoginFailedError(Exception):
    """Raised when maximum login attempts are exceeded."""
    pass

# ── Fake user store (demo) ─────────────────────────────────────────────────────
# In real life: hash passwords and store them securely.
USERS = {
    "john": "secret123",
    "jeya": "welcome@1",
    "jonathan": "pass789",
}

def authenticate(username: str, password: str) -> bool:
    """Return True if username/password is correct, else False."""
    stored = USERS.get(username.lower())
    return stored is not None and stored == password

def prompt_credentials() -> tuple[str, str]:
    """Get credentials from user with basic validation."""
    username = input("Username: ").strip()
    # getpass avoids echoing the password to the console
    password = getpass("Password: ").strip()

    if not username or not password:
        raise ValueError("Username and password cannot be empty.")

    return username, password

def login(max_attempts: int = 3) -> None:
    """Attempt login up to max_attempts; raise LoginFailedError on failure."""
    attempt = 0

    while attempt < max_attempts:
        attempt += 1
        try:
            print(f"\nAttempt {attempt} of {max_attempts}")
            username, password = prompt_credentials()

            # Nested try just to demonstrate per-transaction handling if needed
            try:
                if authenticate(username, password):
                    print(f"✅ Login successful. Welcome, {username}!")
                    return
                else:
                    raise PermissionError("Invalid username or password.")
            except PermissionError as e:
                # Log every failed authentication attempt
                logging.info(f"AUTH FAIL | user='{username}' | reason='{e}' | attempt={attempt}")
                print("❌ Login failed:", e)

        except ValueError as e:
            # Input validation issues (empty/invalid)
            logging.info(f"INPUT ERROR | reason='{e}' | attempt={attempt}")
            print("❌ Input error:", e)

        except KeyboardInterrupt:
            # User interrupted the input
            logging.info(f"INPUT INTERRUPTED | attempt={attempt}")
            print("\n❌ Input interrupted by user.")
            break

        except Exception as e:
            # Catch-all: unexpected errors also get logged
            logging.exception(f"UNEXPECTED ERROR | attempt={attempt} | {e}")
            print("⚠️ Unexpected error occurred. Please try again.")

    # If we exit the loop without returning, we've failed max attempts
    raise LoginFailedError(f"Maximum login attempts ({max_attempts}) exceeded.")

if __name__ == "__main__":
    try:
        login(max_attempts=3)
    except LoginFailedError as e:
        # Final failure gets logged here too for a complete trail
        logging.info(f"LOGIN BLOCKED | reason='{e}' | time='{datetime.now().isoformat()}'")
        print(f"⛔ {e}")
