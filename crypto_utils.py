from cryptography.fernet import Fernet
import os

KEY_FILE = "secret.key"


def load_key():
    if not os.path.exists(KEY_FILE):
        key = Fernet.generate_key()

        with open(KEY_FILE, "wb") as file:
            file.write(key)
    else:
        with open(KEY_FILE, "rb") as file:
            key = file.read()

    return key


key = load_key()
cipher = Fernet(key)


# Encrypt text
def encrypt_text(text):
    return cipher.encrypt(text.encode()).decode()


# Decrypt text
def decrypt_text(text):
    return cipher.decrypt(text.encode()).decode()


# Encrypt whole file
def                             encrypt_file(file_path):
    if not os.path.exists(file_path):
        return

    with open(file_path, "rb") as file:
        data = file.read()

    encrypted_data = cipher.encrypt(data)

    with open(file_path + ".enc", "wb") as file:
        file.write(encrypted_data)

    os.remove(file_path)


# Decrypt whole file
def decrypt_file(file_path):
    encrypted_file = file_path + ".enc"

    # First launch
    if not os.path.exists(encrypted_file):
        return

    with open(encrypted_file, "rb") as file:
        encrypted_data = file.read()

    decrypted_data = cipher.decrypt(encrypted_data)

    with open(file_path, "wb") as file:
        file.write(decrypted_data)