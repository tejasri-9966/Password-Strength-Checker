
# Password Strength Checker

## 1. Project Overview

The Password Strength Checker is a Python-based
cybersecurity project developed as part of my
VirtualWorks Cyber Security Virtual Internship.

It evaluates passwords and classifies them as
Weak, Medium, or Strong based on predefined
security rules.

## 2. Objectives

- Evaluate password length.
- Identify lowercase and uppercase letters.
- Detect digits and special characters.
- Identify commonly used passwords.
- Detect repeated consecutive characters.
- Calculate a password strength score.
- Provide specific suggestions to improve security.

## 3. Technologies Used

- Python 3.13
- Visual Studio Code
- GitHub

## 4. Project Structure

Password-Strength-Checker/
|
|-- password_checker.py
|-- test_runner.py
|-- common_passwords.txt
|-- test_passwords.csv
|-- README.md
|-- scoring_scheme.md
|-- getpass_notes.md

## 5. Scoring Methodology

The checker uses the following scoring rules:

| Condition | Points |
|---|---:|
| Length >= 12 | +2 |
| Length 8 to 11 | +1 |
| Lowercase letter | +1 |
| Uppercase letter | +1 |
| Digit | +1 |
| Special character | +1 |
| Three or more consecutive identical characters | -1 |

Common passwords are automatically classified
as Weak.

### Password Classification

- Strong: 6 points
- Medium: 4–5 points
- Weak: 0–3 points

## 6. Security Features

- Uses Python getpass to hide password input.
- Does not print entered passwords.
- Does not save entered passwords to files.
- Checks against a list of common passwords.
- Detects repeated character sequences.
- Provides specific improvement suggestions.

## 7. How to Run the Project

### Prerequisites

Install Python 3.

### Execution

1. Open the project folder in VS Code.
2. Open the terminal.
3. Run:

python password_checker.py

4. Enter a password when prompted.
5. View the strength score and suggestions.

### Run Automated Tests

Execute:

python test_runner.py

The testing program compares the actual results
against the supplied CSV test cases.

## 8. Testing Results

A total of 21 official test cases were executed.

| Test Metric | Result |
|---|---:|
| Total test cases | 21 |
| Passed | 21 |
| Failed | 0 |
| DISCUSS cases | 2 |

Result: All 21 official test cases passed.

## 9. DISCUSS Cases and Limitations

### Case 1: Long lowercase passphrase

A long lowercase passphrase can receive a low
score because it does not satisfy uppercase,
digit, and special-character requirements.

However, length is an important factor in
password security.

### Case 2: Predictable alphabetic sequence

A password such as Abcdefghijk1! passes all
the character-based rules and receives a
Strong classification.

However, it contains a predictable sequence.

This demonstrates that character diversity
alone cannot determine actual password security.

### Future Improvements

- Add password entropy estimation.
- Detect predictable sequences and dictionary words.
- Use more comprehensive password blocklists.
- Improve resistance to dictionary and
  brute-force guessing.

## 10. Conclusion

The Password Strength Checker demonstrates
basic password security evaluation using Python.

It identifies common passwords, evaluates
character composition, detects repeated
characters, and provides actionable suggestions.

The project successfully passed all 21 supplied
test cases.

## 11. Author

Cyber Security Virtual Intern

VirtualWorks
