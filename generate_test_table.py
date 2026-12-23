#!/usr/bin/env python3
"""
Generates the test table used in README.md.

These are hardcoded DUMMY example passwords used only to demonstrate how
the scoring works — not real credentials, and not read via getpass. The
actual program (password_checker.py) only ever reads a real password
through getpass() and never prints/saves it; this file is purely for
documentation/testing of the scoring logic itself.
"""

from password_checker import evaluate_password

TEST_PASSWORDS = [
    "password123",
    "123456",
    "qwerty",
    "Summer2024",
    "Gh7$kLp9!2mZ",
    "Tr0ub4dor&3xtraSecure!",
    "aaaaaaaaaaaa",
    "P@ssw0rd",
]

def main():
    rows = []
    for pw in TEST_PASSWORDS:
        r = evaluate_password(pw)
        rows.append((pw, r["label"], f"{r['score']}/{r['max_score']}", "; ".join(r["advice"])))

    # Markdown table
    print("| Password | Rating | Score | Advice |")
    print("|---|---|---|---|")
    for pw, label, score, advice in rows:
        pw_display = pw.replace("|", "\\|")
        advice_display = advice.replace("|", "\\|")
        print(f"| `{pw_display}` | {label} | {score} | {advice_display} |")

if __name__ == "__main__":
    main()
