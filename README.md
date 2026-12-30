# PassGuard - Password Strength Checker

## About
PassGuard is a beginner-friendly Python project
that checks password strength and provides tips
to improve password security.

## Features
- Checks password length
- Checks uppercase and lowercase letters
- Checks numbers and special symbols
- Displays Weak, Medium or Strong
- Provides suggestions for improvement
- Hides password input using getpass

## Technologies Used
- Python
- VS Code

## How to Run
1. Install Python.
2. Open the project folder in VS Code.
3. Open the terminal.
4. Run the following command:

   python passguard.py

## Legal and Ethical Note
This project is for educational purposes and
runs locally on your own machine.

## Week 2 – PassGuard Password Checker

### New Features
- Password entropy calculation in bits.
- Common password and dictionary word detection.
- Keyboard sequence detection (qwerty, 1234).
- Repeated character detection.
- Year pattern detection (e.g., 2004, 2024).
- Improved password strength scoring.
- Automated testing using pytest.

### Technologies Used
- Python
- Pytest

### How to Run
1. Install pytest:
   `pip install pytest`
2. Run the program:
   `python passguard.py`
3. Run tests:
   `pytest -v`
### Project Files
- `passguard.py` – Main password checker.
- `common.txt` – List of common passwords.
- `test_passguard.py` – Automated tests.

**Project:** PassGuard – Password Strength Checker

Never scan, attack or test systems that you
do not own or do not have written permission
to test.

Never store or share real passwords.

# PassGuard – Week 3

## Project Overview
PassGuard is a Python-based password security checker that checks password strength and identifies whether a password has appeared in known data breaches using the Have I Been Pwned (HIBP) API.

## Week 3 Objectives
- Implement SHA-1 hashing using Python's hashlib.
- Integrate the Have I Been Pwned Pwned Passwords Range API.
- Apply k-anonymity to protect password privacy.
- Handle network errors and request timeouts.
- Write automated tests using unittest.mock.

## Technologies Used
- Python 3
- hashlib
- requests
- pytest
- Have I Been Pwned API

## How It Works
1. The user enters a password.
2. The password is converted into a SHA-1 hash.
3. The hash is divided into a 5-character prefix and remaining suffix.
4. Only the first 5 characters are sent to the HIBP API.
5. The returned hash list is checked for the matching suffix.
6. The breach count is displayed if a match is found.
7. Network errors and timeouts are handled gracefully.

## Privacy and Security
PassGuard uses the k-anonymity method. The original password is never sent to the HIBP API. Only the first five characters of its SHA-1 hash are transmitted.

## Installation

Install the required library:

```bash
pip install requests pytest
```

## Running the Project

```bash
python passguard.py
```

## Running Tests

```bash
python -m pytest -v
```

## Test Results
The automated tests cover:

- Breached password detection
- Network error handling
- Non-breached password detection
- Timeout handling

**Test Status:** 4 tests passed successfully.

## Project Files

- `passguard.py` – Main password security checker.
- `pwned_check.py` – Password breach checking functionality.
- `test_passguard.py` – Password checker tests.
- `test_pwned.py` – Breach API tests.
- `common.txt` – Common password data.
- `README.md` – Project documentation.

## Conclusion
Week 3 successfully extends PassGuard by integrating the Have I Been Pwned API with SHA-1 hashing and k-anonymity. Automated tests verify password breach detection and error handling.
