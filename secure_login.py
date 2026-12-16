
import hashlib
import secrets
import hmac
import getpass

# Demo login credentials
username = "student"
password = "DemoPassword123"

# Generate random salt
salt = secrets.token_bytes(16)

# Hash the password
stored_hash = hashlib.pbkdf2_hmac(
    "sha256",
    password.encode(),
    salt,
    600000
)

print("===== SECURE LOGIN SYSTEM =====")

user = input("Enter username: ")
pwd = getpass.getpass("Enter password: ")

# Hash entered password
entered_hash = hashlib.pbkdf2_hmac(
    "sha256",
    pwd.encode(),
    salt,
    600000
)

# Verify login
if user == username and hmac.compare_digest(
    entered_hash, stored_hash
):
    print("Login Successful!")
else:
    print("Invalid Username or Password!")
