
import getpass

def check_length(pw):
    return len(pw) >= 12

def check_lowercase(pw):
    return any(c.islower() for c in pw)

def check_uppercase(pw):
    return any(c.isupper() for c in pw)

def check_digit(pw):
    return any(c.isdigit() for c in pw)

def check_symbol(pw):
    return any(not c.isalnum() and not c.isspace() for c in pw)

def check_password(pw):
    score = 0
    tips = []

    checks = [
        (check_length(pw), "Use at least 12 characters"),
        (check_lowercase(pw), "Add a lowercase letter"),
        (check_uppercase(pw), "Add an uppercase letter"),
        (check_digit(pw), "Add at least one number"),
        (check_symbol(pw), "Add at least one symbol")
    ]

    for passed, tip in checks:
        if passed:
            score += 1
        else:
            tips.append(tip)

    if score <= 2:
        strength = "Weak"
    elif score <= 4:
        strength = "Medium"
    else:
        strength = "Strong"

    print("\nPassword Strength:", strength)
    print("Score:", score, "/ 5")

    if tips:
        print("\nSuggestions:")
        for tip in tips:
            print("-", tip)
    else:
        print("Great! All basic checks passed.")

print("===== PASSGUARD =====")
password = getpass.getpass("Enter your password: ")

check_password(password)
