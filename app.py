from cryptography.fernet import Fernet
import hashlib

# =========================
# SHA-256 Hash
# =========================
def generate_hash(text):
    return hashlib.sha256(text.encode()).hexdigest()

# =========================
# Generate AES Key
# =========================
key = Fernet.generate_key()
cipher = Fernet(key)

# =========================
# Encrypt / Decrypt
# =========================
def encrypt(text):
    return cipher.encrypt(text.encode())

def decrypt(text):
    return cipher.decrypt(text).decode()

# =========================
# Main Program
# =========================
def main():
    message = input("Enter a message: ")

    # Hash original
    original_hash = generate_hash(message)
    print("\nOriginal Hash:", original_hash)

    # Encrypt
    encrypted = encrypt(message)
    print("Encrypted:", encrypted)

    # Decrypt
    decrypted = decrypt(encrypted)
    print("Decrypted:", decrypted)

    # Integrity check
    new_hash = generate_hash(decrypted)

    if original_hash == new_hash:
        print("Integrity Verified ✔️")
    else:
        print("Integrity Failed ❌")

    print("\nEncryption Key (demo):", key.decode())

if __name__ == "__main__":
    main()