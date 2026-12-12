# 🔐 Password Complexity Checker

## 📌 Project Overview

The **Password Complexity Checker** is a Python-based cybersecurity project developed as part of my ongoing **Cybersecurity Internship at Prodigy InfoTech**.

The program evaluates password strength by checking whether a password meets essential complexity requirements. It provides feedback to users about missing criteria and suggests improvements to help create stronger passwords.

The main objective of this project is to understand password security fundamentals and the importance of password complexity in protecting user accounts and sensitive information.

## 🎯 Project Objectives

- Understand password security and complexity requirements.
- Implement password validation using Python.
- Use regular expressions for character pattern matching.
- Identify weak passwords based on predefined security criteria.
- Provide actionable feedback to improve password strength.

## ⚙️ Features

The Password Complexity Checker evaluates passwords against five criteria:

| Criteria | Requirement |
|---|---|
| Minimum Length | At least 8 characters |
| Uppercase Letters | At least one uppercase letter (A-Z) |
| Lowercase Letters | At least one lowercase letter (a-z) |
| Numbers | At least one numerical digit (0-9) |
| Special Characters | At least one supported special character |

### Password Evaluation

- **Strong Password:** Displays a success message when all five criteria are satisfied.
- **Weak Password:** Identifies missing requirements and provides suggestions for improvement.

## 🛠️ Technologies Used

- **Programming Language:** Python 3
- **Module:** `re` (Regular Expressions)
- **Concepts:** String Manipulation, Conditional Statements, Functions, Input Validation

## 📂 Project Structure

```text
Task03-Password-Checker/
│
├── Task03-Password-Checker.py
└── README.md
```

## 🚀 Getting Started

### Prerequisites

Make sure Python 3 is installed on your system.

### Installation

1. Clone the repository:

```bash
git clone https://github.com/istarvvx/Prodigy-infotech_intership_tasks.git
```

2. Navigate to the project directory:

```bash
cd Task03-Password-Checker
```

3. Run the Python script:

```bash
python Task03-Password-Checker.py
```

## 💻 Sample Output

**Example 1: Strong Password**

```text
----------------------------------------
Password Complexity Checker
----------------------------------------

Enter your password to check: Cyber@2026

✅ Strong password! Your password meets all recommended criteria. 👍

========================================
```

**Example 2: Weak Password**

```text
----------------------------------------
Password Complexity Checker
----------------------------------------

Enter your password to check: cyber

❌ Weak password. Please improve the following:

Make it at least 8 characters long
Include at least one uppercase letter
Include at least one number
Include at least one special character (e.g. !@#$%^&*)

========================================
```

## 📚 Key Learnings

Through this project, I gained practical experience in:

- Implementing password complexity validation.
- Working with Python regular expressions.
- Understanding password security fundamentals.
- Applying conditional logic to evaluate security requirements.
- Generating dynamic feedback based on validation results.

## ⚠️ Disclaimer

This project is developed strictly for educational purposes as part of my cybersecurity internship.

This is a basic password complexity checker and does not evaluate password entropy, detect breached passwords, or guarantee password security.

## 👨‍💻 Internship Information

**Organization:** Prodigy InfoTech  
**Domain:** Cybersecurity  
**Position:** Cybersecurity Intern  
**Internship Start Date:** 15th November 2026  
**Task:** Task 03 – Password Complexity Checker

---

⭐ If you find this project useful, consider giving the repository a star!

**Learning | Building | Securing**
