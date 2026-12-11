# Task 02 – Image Encryption Using Python

### Prodigy InfoTech | Cybersecurity Internship


## 📌 Project Overview

This project implements a basic image encryption and decryption program using Python.

The program uses pixel manipulation techniques to transform an image based on a user-provided numerical key. Users can select between encryption and decryption operations through a simple command-line interface.

The project demonstrates how Python can be used for image processing and basic data transformation techniques in the context of cybersecurity.

## 🎯 Objectives

- Understand the fundamentals of image manipulation using Python.
- Explore pixel-level image transformations.
- Implement basic image encryption and decryption operations.
- Work with Python libraries for image processing and numerical operations.
- Understand the role of keys in data transformation.

## ⚙️ Technologies & Libraries

- **Python:** Core programming language.
- **Pillow (PIL):** Image loading, processing, and saving.
- **NumPy:** Numerical operations and pixel array manipulation.

## 🚀 Features

- Image encryption using a user-defined numerical key.
- Image decryption functionality.
- Pixel-level image transformation.
- Command-line interface for user interaction.
- Supports loading images from local file paths.
- Automatically saves processed images.

## 🔄 How It Works

The program uses mathematical operations on image pixel values to perform encryption and decryption.

**1. Image Encryption**

- Loads the original image using Pillow.
- Converts the image into a NumPy array.
- Applies a mathematical transformation to pixel values using the encryption key.
- Converts the resulting array back into an image.
- Saves the output as `encrypted_image.png`.

Encryption formula:

`Encrypted Pixel = (Original Pixel × Key) // (Key + 1)`

**2. Image Decryption**

- Loads the encrypted image.
- Converts it into a NumPy array.
- Applies a mathematical transformation using the decryption key.
- Clips pixel values to maintain the valid range of 0–255.
- Saves the output as `decrypted_image.png`.

Decryption formula:

`Decrypted Pixel = (Encrypted Pixel × (Key + 1)) // Key`

## 📂 Project Structure

```text
Task-02-Image-Encryption/
│
├── image-encryption.py
├── encrypted_image.png
├── decrypted_image.png
└── README.md
```

*The generated image files will appear after executing the program.*

## 💻 Installation & Execution

**Step 1: Clone the repository**

```bash
git clone https://github.com/your-username/your-repository.git
```

**Step 2: Navigate to the project directory**

```bash
cd Task-02-Image-Encryption
```

**Step 3: Install the required dependencies**

```bash
pip install pillow numpy
```

**Step 4: Run the Python program**

```bash
python image-encryption.py
```

## 📝 Usage

After running the program, select an operation from the command-line menu:

```text
Image Encryption program.

Type 'e' for image Encryption, 'd' for image decryption, or 'q' to quit.

Your choice:
```

- Enter `e` to encrypt an image.
- Enter `d` to decrypt an image.
- Enter `q` to exit the program.

Provide the encryption/decryption key and the local image file path when prompted.

### Output Files

- `encrypted_image.png` – Generated encrypted image.
- `decrypted_image.png` – Generated decrypted image.

## 📚 Key Learnings

Through this project, I gained practical experience in:

- Python-based image processing.
- Working with Pillow and NumPy.
- Understanding pixel-level image manipulation.
- Implementing mathematical transformations.
- Developing interactive command-line applications.
- Exploring basic concepts of image security.

## ⚠️ Security Disclaimer

This project is an educational demonstration of pixel transformation techniques and should not be considered a secure image encryption solution.

The implemented mathematical transformation uses integer division, which can cause irreversible loss of pixel information. It does not provide modern cryptographic security.

It is intended strictly for learning and experimentation.

## 👨‍💻 Internship Information

**Organization:** Prodigy InfoTech  
**Domain:** Cybersecurity  
**Position:** Cybersecurity Intern  
**Internship Start Date:** 15th November 2026  
**Task:** Task 02 – Image Encryption Using Python

---

⭐ If you find this project interesting, feel free to explore the repository!

**Learning | Building | Securing**
