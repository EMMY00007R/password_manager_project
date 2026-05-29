import tkinter as tk
from tkinter import messagebox
import os
import secrets
import string

from auth import register_user, login_user
from storage import (
    create_password_file,
    add_entry,
    search_entry,
    update_entry,
    delete_entry,
    reveal_password
)
from crypto_utils import encrypt_file, decrypt_file

current_user = None
password_file = None


def generate_password():
    alphabet = string.ascii_letters + string.digits + "!@#$%^&*"
    password = ''.join(secrets.choice(alphabet) for _ in range(16))

    password_entry.delete(0, tk.END)
    password_entry.insert(0, password)


def copy_password():
    password = password_entry.get()

    root.clipboard_clear()
    root.clipboard_append(password)

    messagebox.showinfo("Copied", "Password copied to clipboard")


def register():
    username = username_entry.get()
    password = login_password_entry.get()

    success, message = register_user(username, password)

    if success:
        messagebox.showinfo("Success", message)
    else:
        messagebox.showerror("Error", message)


def login():
    global current_user
    global password_file

    username = username_entry.get()
    password = login_password_entry.get()

    if login_user(username, password):
        current_user = username
        password_file = f"users/{username}_passwords.csv"

        decrypt_file(password_file)
        create_password_file(password_file)

        login_frame.pack_forget()
        app_frame.pack()

        messagebox.showinfo("Success", "Login successful")
    else:
        messagebox.showerror("Error", "Invalid credentials")


def add_password():
    title = title_entry.get()
    password = password_entry.get()
    url = url_entry.get()
    notes = notes_entry.get("1.0", tk.END).strip()

    if not title or not password:
        messagebox.showerror("Error", "Title and password required")
        return

    add_entry(password_file, title, password, url, notes)

    messagebox.showinfo("Success", "Password added")


def search_password():
    title = search_entry_box.get()

    result = search_entry(password_file, title)

    if result:
        result_title.config(text=f"Title: {result['Title']}")
        result_url.config(text=f"URL: {result['URL']}")
        result_notes.config(text=f"Notes: {result['Notes']}")

        hidden_password.set("********")

        reveal_button.config(
            command=lambda: show_password(result['EncryptedPassword'])
        )
    else:
        messagebox.showerror("Error", "Entry not found")


def show_password(encrypted_password):
    password = reveal_password(encrypted_password)
    hidden_password.set(password)


def update_password_entry():
    title = title_entry.get()
    password = password_entry.get()
    url = url_entry.get()
    notes = notes_entry.get("1.0", tk.END).strip()

    success = update_entry(
        password_file,
        title,
        password,
        url,
        notes
    )

    if success:
        messagebox.showinfo("Success", "Entry updated")
    else:
        messagebox.showerror("Error", "Entry not found")


def delete_password_entry():
    title = title_entry.get()

    success = delete_entry(password_file, title)

    if success:
        messagebox.showinfo("Success", "Entry deleted")
    else:
        messagebox.showerror("Error", "Entry not found")


def logout():
    encrypt_file(password_file)

    app_frame.pack_forget()
    login_frame.pack()

    messagebox.showinfo("Logout", "File encrypted successfully")


def on_close():
    if password_file and os.path.exists(password_file):
        encrypt_file(password_file)

    root.destroy()


root = tk.Tk()
root.title("Password Manager")
root.geometry("600x700")


login_frame = tk.Frame(root)
login_frame.pack(pady=20)

tk.Label(login_frame, text="Username").pack()
username_entry = tk.Entry(login_frame, width=30)
username_entry.pack()

tk.Label(login_frame, text="Password").pack()
login_password_entry = tk.Entry(login_frame, show="*", width=30)
login_password_entry.pack()

tk.Button(login_frame, text="Register", command=register).pack(pady=5)
tk.Button(login_frame, text="Login", command=login).pack(pady=5)

app_frame = tk.Frame(root)

tk.Label(app_frame, text="Search Title").pack()
search_entry_box = tk.Entry(app_frame, width=40)
search_entry_box.pack()

tk.Button(app_frame, text="Search", command=search_password).pack(pady=5)

result_title = tk.Label(app_frame, text="Title:")
result_title.pack()

result_url = tk.Label(app_frame, text="URL:")
result_url.pack()

result_notes = tk.Label(app_frame, text="Notes:")
result_notes.pack()

hidden_password = tk.StringVar()
hidden_password.set("********")

password_label = tk.Label(app_frame, textvariable=hidden_password)
password_label.pack()

reveal_button = tk.Button(app_frame, text="Reveal Password")
reveal_button.pack(pady=5)

tk.Label(app_frame, text="Title").pack()
title_entry = tk.Entry(app_frame, width=40)
title_entry.pack()

tk.Label(app_frame, text="Password").pack()
password_entry = tk.Entry(app_frame, width=40)
password_entry.pack()

tk.Label(app_frame, text="URL/Application").pack()
url_entry = tk.Entry(app_frame, width=40)
url_entry.pack()

tk.Label(app_frame, text="Notes").pack()
notes_entry = tk.Text(app_frame, height=5, width=40)
notes_entry.pack()

tk.Button(app_frame, text="Generate Password", command=generate_password).pack(pady=5)
tk.Button(app_frame, text="Copy Password", command=copy_password).pack(pady=5)

tk.Button(app_frame, text="Add Password", command=add_password).pack(pady=5)
tk.Button(app_frame, text="Update Password", command=update_password_entry).pack(pady=5)
tk.Button(app_frame, text="Delete Password", command=delete_password_entry).pack(pady=5)

tk.Button(app_frame, text="Logout", command=logout).pack(pady=20)

root.protocol("WM_DELETE_WINDOW", on_close)

root.mainloop()
