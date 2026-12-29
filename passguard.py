
import math
import re
import string
from pathlib import Path

# Load common passwords
def load_common_passwords():
    file_path = Path(__file__).parent / "common.txt"

    if file_path.exists():
        with open(file_path, "r") as file:
            return [word.strip().lower() for word in file]

    return ["password", "123456", "qwerty", "abc123"]


COMMON_PASSWORDS = load_common_passwords()

# Calculate password entropy
def calculate_entropy(password):
    pool_size = 0

    if any(c.islower() for c in password):
        pool_size += 26
    if any(c.isupper() for c in password):
        pool_size += 26
    if any(c.isdigit() for c in password):
        pool_size += 10
    if any(c in string.punctuation for c in password):
        pool_size += len(string.punctuation)

    if pool_size == 0:
        return 0

    return len(password) * math.log2(pool_size)


# Check common passwords and dictionary words
def check_common_password(password):
    password_lower = password.lower()

    if password_lower in COMMON_PASSWORDS:
        return True

    return any(
        word in password_lower
        for word in COMMON_PASSWORDS
        if len(word) >= 4
    )


# Detect keyboard sequences
def check_keyboard_sequence(password):
    sequences = [
        "qwerty", "asdf", "zxcv",
        "1234", "4321", "qwert",
        "7890", "abcd"
    ]

    password_lower = password.lower()

    return any(seq in password_lower for seq in sequences)


# Detect repeated characters
def check_repeated_characters(password):
    return bool(re.search(r"(.)\1{2,}", password))


# Detect years like 2004 or 2024
def check_year_pattern(password):
    return bool(re.search(r"(19\d{2}|20\d{2})", password))


# Calculate password score
def calculate_score(password):
    score = 0

    if len(password) >= 8:
        score += 1
    if any(c.islower() for c in password):
        score += 1
    if any(c.isupper() for c in password):
        score += 1
    if any(c.isdigit() for c in password):
        score += 1
    if any(c in string.punctuation for c in password):
        score += 1

    return score


# Get password strength
def check_password(password):
    entropy = calculate_entropy(password)
    score = calculate_score(password)
    warnings = []

    if check_common_password(password):
        warnings.append("Common password or dictionary word detected")

    if check_keyboard_sequence(password):
        warnings.append("Keyboard or number sequence detected")

    if check_repeated_characters(password):
        warnings.append("Repeated characters detected")

    if check_year_pattern(password):
        warnings.append("Year pattern detected")

    # Reduce score for detected patterns
    score = max(0, score - len(warnings))

    if score <= 2 or entropy < 28:
        strength = "Weak"
    elif score <= 3 or entropy < 50:
        strength = "Medium"
    else:
        strength = "Strong"

    return {
        "strength": strength,
        "score": score,
        "entropy": round(entropy, 2),
        "warnings": warnings
    }


# Main program
if __name__ == "__main__":
    password = input("Enter your password: ")

    result = check_password(password)

    print("\n----- PassGuard Password Report -----")
    print("Password Strength:", result["strength"])
    print("Score:", result["score"], "/ 5")
    print("Estimated Entropy:", result["entropy"], "bits")

    if result["warnings"]:
        print("\nWarnings:")
        for warning in result["warnings"]:
            print("-", warning)
    else:
        print("No common patterns detected!")

    print("-------------------------------------")
