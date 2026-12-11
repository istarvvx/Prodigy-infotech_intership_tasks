# Task 01 – Caesar Cipher Encryption & Decryption

### Prodigy InfoTech | Cybersecurity Internship

## 📌 Project Overview

This project implements a **Caesar Cipher Encryption and Decryption program using Python**.

The Caesar Cipher is one of the simplest classical encryption techniques. It works by shifting each alphabetic character in a message by a specified number of positions in the alphabet.

The program allows users to encrypt or decrypt messages by providing a custom shift value through a command-line interface.

## 🎯 Objectives

- Understand the fundamentals of classical cryptography.
- Implement a substitution cipher using Python.
- Explore encryption and decryption techniques.
- Understand how shift-based encryption works.
- Strengthen Python programming and problem-solving skills.

## ⚙️ Technologies Used

- **Programming Language:** Python 3
- **Concepts:** Cryptography, String Manipulation, Conditional Statements, Functions.

## 🚀 Features

- Message encryption using a user-defined shift value.
- Message decryption using the reverse shift operation.
- Supports uppercase and lowercase letters.
- Preserves spaces, numbers, and special characters.
- Input validation for encryption and decryption selection.
- Simple command-line interface.

## 🔄 How It Works

The Caesar Cipher uses a substitution technique in which each alphabetic character is shifted by a specified number of positions.

### 1. Encryption

- Takes a message as input.
- Accepts a numerical shift value.
- Shifts each alphabetic character forward.
- Uses modulo 26 to ensure the alphabet wraps around correctly.

**Encryption Formula:**

```text
E(x) = (x + shift) mod 26
```


<img width="683" height="133" alt="Screenshot 2026-12-10 162023" src="https://github.com/user-attachments/assets/8bbccec1-17e8-4506-a402-f18644adcfba" />



### 2. Decryption

- Takes the encrypted message as input.
- Uses the same shift value.
- Shifts each alphabetic character backward to recover the original message.

**Decryption Formula:**

```text
D(x) = (x - shift) mod 26
```


<img width="700" height="133" alt="Screenshot 2026-12-10 162046" src="https://github.com/user-attachments/assets/7d568bb0-12d1-4c11-9b54-447200128810" />



Non-alphabetic characters remain unchanged.

## 📂 Project Structure

```text
Task-01-Caesar-Cipher/
│
├── Task01-Caesar_Cipher.py
└── README.md
```

## 💻 Installation & Execution

### Step 1: Clone the Repository

```bash
git clone https://github.com/your-username/your-repository.git
```

### Step 2: Navigate to the Project Directory

```bash
cd Task-01-Caesar-Cipher
```

### Step 3: Run the Python Program

```bash
python Task01-Caesar_Cipher.py
```

## 📝 Usage

After executing the program, select the desired operation.

```text
Caesar Cipher Encryption / Decryption task.

Please select an option: 'e' for encryption or 'd' for decryption:
```

**For Encryption:**
- Enter `e`.
- Enter the message.
- Provide the shift value.

**For Decryption:**
- Enter `d`.
- Enter the encrypted message.
- Provide the same shift value used during encryption.

### Example

**Input:**

```text
Select option: e
Enter the message: HELLO WORLD
Enter the shift value: 3
```

**Output:**

```text
Encrypted Message: KHOOR ZRUOG
```

To decrypt, use the encrypted message with the same shift value.

## 📚 Key Learnings

Through this project, I gained practical experience in:

- Understanding classical encryption techniques.
- Implementing encryption and decryption logic.
- Working with ASCII values and character manipulation.
- Using modular arithmetic in cryptography.
- Developing interactive Python applications.
- Understanding the limitations of traditional substitution ciphers.

## ⚠️ Security Disclaimer

The Caesar Cipher is a classical educational encryption technique and is not suitable for protecting sensitive information.

It has a very small key space and can easily be broken using brute-force techniques or frequency analysis.

This project is intended strictly for educational purposes.

## 👨‍💻 Internship Information

| Category | Details |
|---|---|
| Organization | Prodigy InfoTech |
| Internship | Cybersecurity |
| Position | Cybersecurity Intern |
| Start Date | 15th November 2026 |
| Task | Task 01 – Caesar Cipher |

---

⭐ Feel free to explore the project and follow my cybersecurity learning journey!

**Learning | Building | Securing**
