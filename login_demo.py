
# CodeAlpha - Secure Coding Review
# Original Vulnerable Login Application

print("===== LOGIN SYSTEM =====")

# Hardcoded credentials (security weakness)
username = "student"
password = "12345"

# Get user input
user = input("Enter username: ")
pwd = input("Enter password: ")

# Check login details
if user == username and pwd == password:
    print("Login Successful!")
else:
    print("Invalid Username or Password!")
