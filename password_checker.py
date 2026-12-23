#!/usr/bin/env python3
"""
Password Strength Checker
--------------------------
Reads a password (hidden input, never echoed or saved), scores it against
a set of rules, and reports Weak / Medium / Strong with specific advice
for every rule it fails.

Privacy note: the password is read with getpass() so it is never shown on
screen, and this script never prints, logs, or writes the password to any
file. Only the score and advice are shown.
"""

import re
import getpass

# A short list of very common / breached passwords. If the password matches
# one of these (case-insensitive), it is always rated Weak, no matter what
# else is true about it.
COMMON_PASSWORDS = {
    "password", "123456", "12345678", "123456789", "qwerty", "qwerty123",
    "abc123", "password1", "password123", "111111", "123123", "letmein",
    "iloveyou", "admin", "welcome", "monkey", "dragon", "football",
    "123321", "000000", "1q2w3e4r", "sunshine", "princess", "trustno1",
}

SPECIAL_CHARS = set("!@#$%^&*()-_=+[]{};:'\",.<>/?\\|`~")


def has_long_repeat(password, run_length=4):
    """True if the same character repeats run_length or more times in a row."""
    return re.search(r"(.)\1{" + str(run_length - 1) + ",}", password) is not None


def evaluate_password(password):
    """
    Scores a password and returns a dict with:
      - score: numeric score
      - max_score: the highest score possible
      - label: "Weak", "Medium", or "Strong"
      - advice: list of specific, actionable improvement strings
      - flags: dict of which individual checks passed (for the README/tests)
    This function does no I/O: it never prints or saves the password.
    """
    length = len(password)
    advice = []

    checks = {
        "length": length >= 12,
        "lowercase": any(c.islower() for c in password),
        "uppercase": any(c.isupper() for c in password),
        "digit": any(c.isdigit() for c in password),
        "special": any(c in SPECIAL_CHARS for c in password),
    }

    points = {
        "length": 2,
        "lowercase": 1,
        "uppercase": 1,
        "digit": 1,
        "special": 1,
    }
    max_score = sum(points.values())  # 6

    score = sum(points[rule] for rule, passed in checks.items() if passed)

    if not checks["length"]:
        advice.append(f"Make it at least 12 characters long (currently {length}).")
    if not checks["lowercase"]:
        advice.append("Add at least one lowercase letter (a-z).")
    if not checks["uppercase"]:
        advice.append("Add at least one uppercase letter (A-Z).")
    if not checks["digit"]:
        advice.append("Add at least one digit (0-9).")
    if not checks["special"]:
        advice.append("Add at least one special character (e.g. ! @ # $ % ^ & *).")

    is_common = password.lower() in COMMON_PASSWORDS
    has_repeat = has_long_repeat(password)

    if has_repeat:
        score = max(0, score - 2)
        advice.append("Avoid long runs of the same character (e.g. 'aaaa', '1111').")

    if is_common:
        score = 0
        advice.insert(0, "This is one of the most common/breached passwords in the world — never use it, no matter how it otherwise scores.")

    if score >= 5:
        label = "Strong"
    elif score >= 3:
        label = "Medium"
    else:
        label = "Weak"

    if not advice:
        advice.append("Looks good — no changes needed.")

    return {
        "score": score,
        "max_score": max_score,
        "label": label,
        "advice": advice,
        "flags": {**checks, "is_common": is_common, "has_repeat": has_repeat},
    }


def print_report(result):
    print(f"\nStrength: {result['label']}  (score {result['score']}/{result['max_score']})")
    print("Advice:")
    for line in result["advice"]:
        print(f"  - {line}")


def main():
    # getpass() hides the input on screen. The password is held only in a
    # local variable for the lifetime of this call and is never printed,
    # logged, or written to disk anywhere in this program.
    password = getpass.getpass("Enter a password to check (input hidden): ")
    result = evaluate_password(password)
    print_report(result)
    # 'password' goes out of scope here and is never saved.


if __name__ == "__main__":
    main()
