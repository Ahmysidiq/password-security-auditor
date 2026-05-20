# Password Security Auditor

A professional Python CLI tool that analyzes password strength, detects weak patterns, and provides security recommendations.

Built as part of my cybersecurity internship tasks at CovalentX.

---

## Features

- Password strength analysis
- Weak password detection
- Sequential pattern detection
- Repeated character analysis
- Keyboard pattern detection
- Uppercase/lowercase checks
- Number detection
- Special character detection
- Security scoring system
- Actionable security recommendations

---

## Technologies Used

- Python 3
- Regular Expressions (`re`)
- String Processing
- Git
- GitHub

---

## Project Structure

```bash
password-security-auditor/
│
├── src/
│   └── checker.py
│
├── screenshots/
├── docs/
├── README.md
```

---

## How It Works

The program evaluates passwords using multiple security checks:

- Length analysis
- Character diversity analysis
- Pattern recognition
- Dictionary-based weak password detection
- Sequential pattern analysis
- Repetition detection

The final security score determines whether the password is:

- WEAK
- MODERATE
- STRONG

---

## Example Output

```text
==================================================
      Password Complexity Checker
==================================================

Enter your password: P@ssw0rd123

==================================================
PASSWORD ANALYSIS
==================================================

Password Strength: MODERATE
Security Score: 6/10

Recommendations:
- Avoid predictable password patterns
- Use longer passwords
```

---

## Installation

Clone the repository:

```bash
git clone YOUR_GITHUB_LINK
```

Navigate into the project directory:

```bash
cd password-security-auditor
```

Run the tool:

```bash
python src/password_check.py
```

---

## Security Concepts Covered

- Password policies
- Authentication security
- Dictionary attack prevention
- Sequential pattern detection
- Brute-force resistance
- Secure password creation

---

## Educational Purpose

This project was developed for cybersecurity learning and internship training purposes.

---

---

## Author

Ahmed Abubakar
