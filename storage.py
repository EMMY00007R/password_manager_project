import csv
import os
from crypto_utils import encrypt_text, decrypt_text


# Create CSV file
def create_password_file(file_path):
    if not os.path.exists(file_path):
        with open(file_path, "w", newline="") as file:
            writer = csv.writer(file)

            writer.writerow([
                "Title",
                "EncryptedPassword",
                "URL",
                "Notes"
            ])


# Add entry
def add_entry(file_path, title, password, url, notes):
    encrypted_password = encrypt_text(password)

    with open(file_path, "a", newline="") as file:
        writer = csv.writer(file)

        writer.writerow([
            title,
            encrypted_password,
            url,
            notes
        ])


# Search entry
def search_entry(file_path, search_title):
    if not os.path.exists(file_path):
        return None

    with open(file_path, "r") as file:
        reader = csv.DictReader(file)

        for row in reader:
            if row.get("Title", "").lower() == search_title.lower():
                return row

    return None


# Reveal password
def reveal_password(encrypted_password):
    return decrypt_text(encrypted_password)


# Update entry
def update_entry(file_path, title, new_password, new_url, new_notes):
    rows = []
    updated = False

    if not os.path.exists(file_path):
        return False

    with open(file_path, "r") as file:
        reader = csv.DictReader(file)

        for row in reader:
            if row.get("Title", "").lower() == title.lower():
                row["EncryptedPassword"] = encrypt_text(new_password)
                row["URL"] = new_url
                row["Notes"] = new_notes
                updated = True

            rows.append(row)

    with open(file_path, "w", newline="") as file:
        fieldnames = [
            "Title",
            "EncryptedPassword",
            "URL",
            "Notes"
        ]

        writer = csv.DictWriter(file, fieldnames=fieldnames)

        writer.writeheader()
        writer.writerows(rows)

    return updated


# Delete entry
def delete_entry(file_path, title):
    rows = []
    deleted = False

    if not os.path.exists(file_path):
        return False

    with open(file_path, "r") as file:
        reader = csv.DictReader(file)

        for row in reader:
            if row.get("Title", "").lower() != title.lower():
                rows.append(row)
            else:
                deleted = True

    with open(file_path, "w", newline="") as file:
        fieldnames = [
            "Title",
            "EncryptedPassword",
            "URL",
            "Notes"
        ]

        writer = csv.DictWriter(file, fieldnames=fieldnames)

        writer.writeheader()
        writer.writerows(rows)

    return deleted