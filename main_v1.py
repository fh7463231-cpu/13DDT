import sqlite3
import tkinter as tk
from tkinter import messagebox

root = tk.Tk()
root.title("Entry-Level & Casual Job Hub - Login")
root.geometry("400x300")

title_label = tk.Label(root, text="System Login", font=("Arial", 16, "bold"))
title_label.pack(pady=20)

username_label = tk.Label(root, text="Username:")
username_label.pack()
username_entry = tk.Entry(root)
username_entry.pack(pady=5)

password_label = tk.Label(root, text="Password:")
password_label.pack()
password_entry = tk.Entry(root, show="*")
password_entry.pack(pady=5)


def check_login():
    entered_user = username_entry.get()
    entered_password = password_entry.get()

    if entered_user == "" or entered_password == "":
        messagebox.showerror("Error", "Fields cannot be empty.")
        return

    try:
        conn = sqlite3.connect('Job_finder.db')
        cursor = conn.cursor()

        query = "SELECT * FROM Users WHERE username = ? AND password = ?"
        cursor.execute(query, (entered_user, entered_password))

        user_record = cursor.fetchone()
        conn.close()

        if user_record:
            user_role = user_record[3]
            messagebox.showinfo("Success", f"Login successful!\nWelcome back, {entered_user}!")
        else:
            messagebox.showerror("Failed", "Incorrect username or password. Please try again.")

    except sqlite3.Error as e:
        messagebox.showerror("Database Error", f"Could not connect to database: {e}")

login_button = tk.Button(root, text="Login", command=check_login, bg="lightblue")
login_button.pack(pady=20)

root.mainloop()