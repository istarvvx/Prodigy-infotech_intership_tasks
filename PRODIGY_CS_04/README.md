# ⌨️ Simple Keylogger Using Python

## 📌 Project Overview

The **Simple Keylogger** is a Python-based project developed as part of my ongoing **Cybersecurity Internship at Prodigy InfoTech**.

This project demonstrates keyboard event monitoring using Python's `pynput` library. It captures keyboard events and records the detected key presses into a local text file.

The objective is to understand how keyboard event monitoring works and explore its relevance to cybersecurity, particularly in the context of keylogging threats and endpoint security.

## 🎯 Project Objectives

- Understand the fundamentals of keylogging.
- Explore keyboard event monitoring using Python.
- Learn how to work with Python libraries for input event handling.
- Implement basic file handling to record keyboard events.
- Understand the security and privacy risks associated with keyloggers.

## ⚙️ Features

- Monitors keyboard key press events.
- Records captured key events in a text file (`keylog.txt`).
- Uses Python's `pynput` library for keyboard event monitoring.
- Stops monitoring when the Escape key is released.
- Stores recorded events locally.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python 3 | Core programming language |
| pynput | Keyboard event monitoring |
| File Handling | Recording keyboard events |
| Text Files | Storing captured key events |

## 📂 Project Structure

```text
Task04-Simple-Keylogger/
│
├── simplekeylogger.py
└── README.md
```

*Note: `keylog.txt` is generated when the program runs.*

## 🚀 Getting Started

### Prerequisites

- Python 3 installed on your system.
- Required Python library: `pynput`.

### Installation

**1. Clone the repository**

```bash
git clone https://github.com/istarvvx/Prodigy-infotech_intership_tasks.git
```

**2. Navigate to the project directory**

```bash
cd Task04-Simple-Keylogger
```

**3. Install the required dependency**

```bash
pip install pynput
```

**4. Run the Python program**

```bash
python simplekeylogger.py
```

## 💻 Working Principle

The program uses two main event-handling functions:

**1. `on_press()`**

Detects keyboard press events and appends the corresponding key representation to a local text file named `keylog.txt`.

**2. `on_release()`**

Monitors key release events and terminates the listener when the Escape key is released.

The program uses `Listener` from the `pynput.keyboard` module to monitor keyboard events.

## 📚 Key Learnings

Through this project, I gained practical experience in:

- Keyboard event monitoring using Python.
- Working with third-party Python libraries.
- Event-driven programming.
- File handling and data recording.
- Understanding keylogging techniques and associated cybersecurity risks.
- Exploring endpoint security and user privacy considerations.

## 🔒 Ethical Considerations & Disclaimer

This project is developed strictly for educational and cybersecurity learning purposes as part of my internship.

Keylogging technology can be misused to capture sensitive information, including passwords and private communications.

- Use this program only in an isolated testing environment on systems you own or have explicit permission to test.
- Do not use it to monitor other users or collect their sensitive information.
- Do not distribute or deploy it without appropriate authorization and informed consent.

The purpose of this project is to understand keylogging mechanisms and develop awareness of related security threats.

---

⭐ If you find this project interesting, feel free to explore my other cybersecurity projects!

**Learning | Building | Securing**
