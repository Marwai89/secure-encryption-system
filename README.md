# 🔐 Secure Encryption & Integrity Application

## 📌 Project Overview
This project is a simple security application developed using Python.  
It demonstrates core cryptography concepts including hashing, encryption, decryption, and integrity verification.

The system allows a user to input a message, encrypt it using symmetric encryption (Fernet/AES-style), and verify its integrity using SHA-256 hashing.

---

## ⚙️ Features

### 🔐 1. SHA-256 Hashing
The application generates a SHA-256 hash of the input message.  
This hash acts as a unique digital fingerprint used to verify data integrity.

---

### 🔒 2. Symmetric Encryption (AES - Fernet)
The message is encrypted using the Fernet library (symmetric encryption).  
This ensures confidentiality by making the data unreadable without the encryption key.

---

### 🔓 3. Decryption
The encrypted message can be decrypted back to its original form using the same key.

---

### 🧪 4. Integrity Verification
After decryption, the program compares the original hash with the new hash to ensure the data has not been modified.

---

## 🧠 CIA Triad Explanation

### 🔐 Confidentiality
Achieved through encryption (Fernet), ensuring only authorized access to the data.

### 🧪 Integrity
Ensured using SHA-256 hashing, which detects any changes in the message.

### 📦 Availability
The system is lightweight and always available for encryption and decryption operations.

---

## 🎲 Randomness & Entropy
The encryption key is randomly generated using Fernet's key generation method.  
This randomness (entropy) ensures strong security and makes it difficult for attackers to predict or replicate the key.

---

## ▶️ How It Works

1. User enters a message  
2. SHA-256 hash is generated  
3. Message is encrypted using symmetric encryption  
4. Message is decrypted back  
5. Hash comparison is performed to verify integrity  

---

## 💻 Example Output

Enter a message: hello

Original Hash: 2cf24dba5fb0a30e26e83b2ac5b9e29e1b161e5c1fa7425e73043362938b9824  
Encrypted: gAAAAAB...  
Decrypted: hello  
Integrity Verified ✔️  

---

## 🛠️ Technologies Used
- Python
- hashlib (SHA-256)
- cryptography (Fernet encryption)

---

## 🎯 Learning Outcomes
This project demonstrates:

- Basic cryptographic principles
- SHA-256 hashing for integrity
- Symmetric encryption (AES-style)
- Role of randomness in cryptographic security
- CIA Triad (Confidentiality, Integrity, Availability)

---

## 👩‍💻 Author
Student Cryptography Security Project
