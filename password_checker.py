
"""Password Strength Checker - VirtualWorks Cyber Security Internship"""

from getpass import getpass
from pathlib import Path


def load_common(path="common_passwords.txt"):
    """Load common passwords into a lowercase set."""
    lines = Path(path).read_text(encoding="utf-8").splitlines()

    return {
        line.strip().lower()
        for line in lines
        if line.strip() and not line.startswith("#")
    }


def check(password, common):
    """Return password label, score and improvement advice."""

    advice = []
    score = 0

    # 1. Check empty password
    if not password:
        advice.append("Enter a password.")
        return "Weak", 0, advice

    # 2. Check common passwords
    if password.lower() in common:
        advice.append(
            "This password is on the list of very common passwords; attackers try these first."
        )
        return "Weak", 0, advice

    # 3. Check password length
    if len(password) >= 12:
        score += 2
    elif len(password) >= 8:
        score += 1
        advice.append("Use at least 12 characters for better security.")
    else:
        advice.append(
            f"Use at least 8 characters (yours has {len(password)})."
        )

    # 4. Check lowercase letters
    if any(char.islower() for char in password):
        score += 1
    else:
        advice.append("Add a lowercase letter.")

    # 5. Check uppercase letters
    if any(char.isupper() for char in password):
        score += 1
    else:
        advice.append("Add an uppercase letter.")

    # 6. Check digits
    if any(char.isdigit() for char in password):
        score += 1
    else:
        advice.append("Add a digit.")

    # 7. Check special characters
    if any(not char.isalnum() for char in password):
        score += 1
    else:
        advice.append("Add a special character.")

    # 8. Detect three or more consecutive identical characters
    repeated = any(
        password[i] == password[i + 1] == password[i + 2]
        for i in range(len(password) - 2)
    )

    if repeated:
        score -= 1
        advice.append(
            "Avoid three or more identical characters in a row."
        )

    # 9. Determine password strength
    if score < 0:
        score = 0

    if score == 6:
        label = "Strong"
    elif score >= 4:
        label = "Medium"
    else:
        label = "Weak"

    # 10. Return results
    return label, score, advice


def main():

    common = load_common()

    password = getpass("Password (hidden): ")

    label, score, advice = check(password, common)

    print(f"\nStrength: {label} (score {score})")

    if advice:
        print("\nSuggestions:")
        for tip in advice:
            print(" -", tip)
    else:
        print("\nGood job! All scoring checks passed.")

    # Do not print or save the password.
    password = None


if __name__ == "__main__":
    main()
