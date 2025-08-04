import tkinter as tk
from tkinter import messagebox, simpledialog
import re

# Stored user details (you can change these)
stored_first_name = "John"
stored_last_name = "Doe"
stored_email = "user@example.com"
stored_password = "mypassword123"

# Email validation
def is_valid_email(email):
    pattern = r'^[\w\.-]+@[\w\.-]+\.\w+$'
    return re.match(pattern, email)

# Main login validation
def validate_input():
    first_name = first_name_entry.get()
    last_name = last_name_entry.get()
    email = email_entry.get()
    password = password_entry.get()

    # Basic checks
    if not first_name or not last_name:
        messagebox.showerror("Input Error", "Please enter both first and last name.")
        return
    if not is_valid_email(email):
        messagebox.showerror("Email Error", "Please enter a valid email.")
        return
    if len(password) < 8:
        messagebox.showerror("Password Error", "Password must be more than 8 characters.")
        return

    # Ask to continue login
    confirm = messagebox.askyesno("Login", "Do you want to login?")
    if confirm:
        entered_email = simpledialog.askstring("Login", "Enter email:")
        entered_pass = simpledialog.askstring("Login", "Enter password:", show="*")

        if entered_email == stored_email and entered_pass == stored_password:
            messagebox.showinfo("Success", "You logged in successfully!")
        else:
            messagebox.showerror("Failed", "Incorrect credentials!")

# GUI Window
root = tk.Tk()
root.title("Login Page")
root.geometry("300x300")

tk.Label(root, text="First Name").pack()
first_name_entry = tk.Entry(root)
first_name_entry.pack()

tk.Label(root, text="Last Name").pack()
last_name_entry = tk.Entry(root)
last_name_entry.pack()

tk.Label(root, text="Email").pack()
email_entry = tk.Entry(root)
email_entry.pack()

tk.Label(root, text="Password").pack()
password_entry = tk.Entry(root, show="*")
password_entry.pack()

tk.Button(root, text="Submit", command=validate_input).pack(pady=10)

root.mainloop()