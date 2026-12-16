# SECURE CODING REVIEW REPORT

## 1. Introduction

Secure Coding Review is a cybersecurity project that identifies security vulnerabilities in a Python login application and provides solutions to improve application security.

## 2. Project Objective

- Identify security vulnerabilities.
- Understand insecure coding practices.
- Improve password security.
- Learn secure authentication methods.
- Recommend secure coding practices.

## 3. Programming Language

Python

## 4. Application Reviewed

Simple Login Authentication System.

## 5. Security Vulnerabilities Identified

### Vulnerability 1: Hardcoded Credentials

Description:
The original application stores the username and password directly in the source code.

Risk:
Anyone who can access the source code may discover the credentials.

Solution:
Avoid writing real credentials directly in source code. Use secure credential storage.

### Vulnerability 2: Plain Text Password

Description:
The original application compares the password directly without hashing.

Risk:
Plain-text passwords can be exposed if the application stores or reveals them.

Solution:
Use password hashing with a unique salt.

### Vulnerability 3: Password Visibility

Description:
Normal input displays the password while typing.

Risk:
Someone looking at the screen may see the password.

Solution:
Use Python's getpass module to hide password input.

## 6. Security Improvements

- Implemented password hashing using PBKDF2.
- Generated a random salt.
- Used hidden password input.
- Used constant-time hash comparison.
- Improved password handling.

## 7. Testing

Test Case 1:
Correct username and password.

Expected Result:
Login Successful.

Test Case 2:
Incorrect username and password.

Expected Result:
Invalid Username or Password.

## 8. Tools Used

- Python
- Visual Studio Code
- Bandit Security Analyzer
- Manual Code Review

## 9. Conclusion

This project demonstrates how to identify common security vulnerabilities in a Python login application and improve its security through secure coding practices. It provides practical knowledge about password protection and secure authentication.