import tkinter as tk
from tkinter import messagebox
from tkinter import ttk  
import sqlite3

DB_PATH = r"C:\Users\maggi\Desktop\13DDT\Job_finder"

root = tk.Tk()
root.title("Entry-Level & Casual Job Hub - Login")
root.geometry("400x300")

def open_browse_jobs():
    browse_win = tk.Toplevel()
    browse_win.title("Browse Casual Jobs")
    browse_win.geometry("700x400")
    
    title_label = tk.Label(browse_win, text="Available Jobs", font=("Arial", 16, "bold"))
    title_label.pack(pady=10)

    columns = ("job_id", "title", "company", "wage", "desc")
    job_tree = ttk.Treeview(browse_win, columns=columns, show="headings", height=10)
    
    job_tree.heading("job_id", text="ID")
    job_tree.column("job_id", width=50, anchor="center")
    
    job_tree.heading("title", text="Job Title")
    job_tree.column("title", width=150)
    
    job_tree.heading("company", text="Company")
    job_tree.column("company", width=120)
    
    job_tree.heading("wage", text="Hourly Wage ($)")
    job_tree.column("wage", width=100, anchor="center")
    
    job_tree.heading("desc", text="Description")
    job_tree.column("desc", width=250)
    
    job_tree.pack(pady=10, padx=20, fill="both", expand=True)

    try:
        conn = sqlite3.connect(DB_PATH)
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM Jobs")
        records = cursor.fetchall()
        
        for row in records:
            job_tree.insert("", tk.END, values=row)
            
        conn.close()
    except sqlite3.Error as e:
        messagebox.showerror("Database Error", f"Could not load jobs: {e}")

def open_dashboard(username, role):
    dashboard = tk.Toplevel()
    dashboard.title(f"Job Hub Dashboard - Welcome {username}")
    dashboard.geometry("600x400")
    dashboard.protocol("WM_DELETE_WINDOW", root.destroy)
    
    welcome_label = tk.Label(dashboard, text=f"Welcome back, {username}!", font=("Arial", 16, "bold"))
    welcome_label.pack(pady=20)
    
    role_label = tk.Label(dashboard, text=f"Account Type: {role}", font=("Arial", 11, "italic"), fg="gray")
    role_label.pack()

    if role == "Admin":
        admin_frame = tk.LabelFrame(dashboard, text=" Administrator Tools ", padx=10, pady=10)
        admin_frame.pack(pady=20, fill="both", expand=True, padx=20)
        
        btn_add = tk.Button(admin_frame, text="Post a New Casual Job", width=35, bg="lightgreen")
        btn_add.pack(pady=10)
        
        btn_manage = tk.Button(admin_frame, text="Manage Existing Job Listings", width=35)
        btn_manage.pack(pady=10)
        
    else:
        user_frame = tk.LabelFrame(dashboard, text=" Job Seeker Menu ", padx=10, pady=10)
        user_frame.pack(pady=20, fill="both", expand=True, padx=20)
        
        btn_search = tk.Button(user_frame, text="Browse & Search Casual Jobs", width=35, bg="lightblue", command=open_browse_jobs)
        btn_search.pack(pady=10)
        
        btn_apps = tk.Button(user_frame, text="View My Applications", width=35)
        btn_apps.pack(pady=10)

    def logout():
        dashboard.destroy()
        root.deiconify()
        username_entry.delete(0, tk.END)
        password_entry.delete(0, tk.END)

    btn_logout = tk.Button(dashboard, text="Logout", command=logout, fg="red")
    btn_logout.pack(pady=10)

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
        messagebox.showwarning("Error", "Fields cannot be empty!")
        return 
        
    try:
        conn = sqlite3.connect(DB_PATH)
        cursor = conn.cursor()
        query = "SELECT * FROM Users WHERE username = ? AND password = ?"
        cursor.execute(query, (entered_user, entered_password))
        user_record = cursor.fetchone()
        conn.close()
        
        if user_record:
            user_role = user_record[3]
            messagebox.showinfo("Success", "Login successful!")
            root.withdraw()
            open_dashboard(entered_user, user_role)
        else:
            messagebox.showerror("Failed", "Incorrect username or password. Please try again.")
            
    except sqlite3.Error as e:
        messagebox.showerror("Database Error", f"Could not connect to database: {e}")

login_button = tk.Button(root, text="Login", command=check_login, bg="lightblue")
login_button.pack(pady=20)

root.mainloop()