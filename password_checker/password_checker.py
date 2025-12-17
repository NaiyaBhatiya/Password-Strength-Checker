"""
Password Strength Checker
Simple CLI that rates passwords and gives improvement suggestions.
Requires: Python 3.8+
"""

import re
import sys
from pathlib import Path

COMMON_PASSWORDS = {
    # small sample list. You can expand by loading a file.
    "123456", "password", "12345678", "qwerty", "abc123", "111111", "letmein", "monkey"
}

def score_password(pw: str) -> dict:
    if not pw:
        return {"score": 0, "rating": "Invalid", "reasons": ["Empty password"]}

    reasons = []
    score = 0

    # length scoring
    if len(pw) >= 12:
        score += 3
    elif len(pw) >= 8:
        score += 2
    elif len(pw) >= 6:
        score += 1
    else:
        reasons.append("Too short (less than 6 characters)")

    # character class checks
    classes = 0
    classes += bool(re.search(r"[a-z]", pw))
    classes += bool(re.search(r"[A-Z]", pw))
    classes += bool(re.search(r"\d", pw))
    classes += bool(re.search(r"[^\w\s]", pw))  # symbols

    score += classes  # adds 0-4 points

    if classes < 3:
        reasons.append("Use a mix of uppercase, lowercase, digits, and symbols")

    # repeated characters check (simple)
    if re.search(r"(.)\1\1", pw):  # three repeating characters
        reasons.append("Avoid repeated characters like 'aaa' or '111'")

    # basic common-password check
    if pw.lower() in COMMON_PASSWORDS or pw in {"123456789", "passw0rd"}:
        reasons.append("Password is common or easily guessable")

    # final rating
    if score >= 6 and not reasons:
        rating = "Strong"
    elif score >= 4:
        rating = "Medium"
    else:
        rating = "Weak"

    return {"score": score, "rating": rating, "reasons": reasons}

def interactive():
    print("Password Strength Checker. Type 'exit' to quit.")
    while True:
        try:
            pw = input("Enter password: ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\nExiting.")
            break
        if pw.lower() in {"exit", "quit"}:
            break
        result = score_password(pw)
        print(f"Rating: {result['rating']}  (score: {result['score']})")
        if result["reasons"]:
            print("Suggestions:")
            for r in result["reasons"]:
                print(" -", r)
        else:
            print("Good: no obvious issues found.")
        print()

if __name__ == "__main__":
    # allow quick single-password check via command line argument
    if len(sys.argv) > 1:
        p = sys.argv[1]
        out = score_password(p)
        print(f"Password: {p}\nRating: {out['rating']} (score: {out['score']})")
        if out["reasons"]:
            print("Suggestions:")
            for r in out["reasons"]:
                print(" -", r)
    else:
        interactive()
