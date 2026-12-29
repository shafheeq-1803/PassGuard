
from passguard import (
    check_password,
    calculate_entropy,
    check_common_password,
    check_keyboard_sequence,
    check_repeated_characters,
    check_year_pattern
)


def test_weak_password():
    assert check_password("123456")["strength"] == "Weak"


def test_common_password():
    assert check_common_password("password") is True


def test_keyboard_sequence():
    assert check_keyboard_sequence("qwerty123") is True


def test_repeated_characters():
    assert check_repeated_characters("aaaaaaa") is True


def test_year_pattern():
    assert check_year_pattern("Password2024!") is True


def test_entropy():
    assert calculate_entropy("Abc123!") > 0


def test_strong_password():
    assert check_password("R8#mP2!vL9@xQ")["strength"] == "Strong"


def test_password2024_warnings():
    result = check_password("Password2024!")
    assert any("dictionary" in w for w in result["warnings"])
    assert any("Year" in w for w in result["warnings"])


def test_no_keyboard_sequence():
    assert check_keyboard_sequence("Myp@ssK9") is False


def test_no_repeated_characters():
    assert check_repeated_characters("Abc123!") is False
