from tkinter import *
from tkinter import filedialog, messagebox
from cryptography.fernet import Fernet
import base64
import hashlib

# Convert password to key
def generate_key(password):
    key = hashlib.sha256(password.encode()).digest()
    return base64.urlsafe_b64encode(key)

# Encrypt file
def encrypt_file():
    file_path = filedialog.askopenfilename() 
    password = entry.get()

    if not password:
        messagebox.showerror("Error", "Enter password")
        return

    key = generate_key(password)
    f = Fernet(key)

    try:
        with open(file_path, "rb") as file:
            data = file.read()

        encrypted = f.encrypt(data)

        with open(file_path, "wb") as file:
            file.write(encrypted)

        messagebox.showinfo("Success", "File Encrypted!")

    except:
        messagebox.showerror("Error", "Encryption failed")

# Decrypt file
def decrypt_file():
    file_path = filedialog.askopenfilename()
    password = entry.get()

    if not password:
        messagebox.showerror("Error", "Enter password")
        return

    key = generate_key(password)
    f = Fernet(key)

    try:
        with open(file_path, "rb") as file:
            data = file.read()

        decrypted = f.decrypt(data)

        with open(file_path, "wb") as file:
            file.write(decrypted)

        messagebox.showinfo("Success", "File Decrypted!")

    except:
        messagebox.showerror("Error", "Wrong Password or File!")

# GUI
root = Tk()
root.title("File Encryption Tool")
root.geometry("400x250")

Label(root, text="Enter Password:", font=("Arial", 12)).pack(pady=10)

entry = Entry(root, show="*", width=30)
entry.pack(pady=5)

Button(root, text="Encrypt File", command=encrypt_file, bg="green", fg="white").pack(pady=10)

Button(root, text="Decrypt File", command=decrypt_file, bg="blue", fg="white").pack(pady=10)

root.mainloop()