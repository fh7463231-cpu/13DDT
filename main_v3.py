import tkinter as tk
from tkinter import messagebox
from tkinter import ttk  
import sqlite3

import os
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.path.join(BASE_DIR, "Job_finder.db")

root = tk.Tk()
root.title("Entry-Level & Casual Job Hub - Login")
root.geometry("400x300")

#Post new job part(admin only)
def open_post_job():
    post_win = tk.Toplevel()
    post_win.title("Admin - Post a New Casual Job")
    post_win.geometry("400x500")

    tk.Label(post_win, text="Create a New Job Listing", font=("Arial", 14, "bold")).pack(pady=15)

    tk.Label(post_win, text="Job Title:").pack()
    title_entry = tk.Entry(post_win, width=30)
    title_entry.pack(pady=5)

    tk.Label(post_win, text="Company Name:").pack()
    entry_company = tk.Entry(post_win, width=30)
    entry_company.pack(pady=5)

    tk.Label(post_win, text="Hourly Wage ($):").pack()
    wage_entry = tk.Entry(post_win, width=30)
    wage_entry.pack(pady=5)

    tk.Label(post_win, text="Job Description:").pack()
    desc_entry = tk.Text(post_win, width=30, height=5)
    desc_entry.pack(pady=5)

    def submit_job():
        title = title_entry.get()
        company = entry_company.get()
        wage = wage_entry.get()
        desc = desc_entry.get("1.0", tk.END).strip()

        if not title or not company or not wage or not desc:
            messagebox.showwarning("Input Error", "All fields are required!", parent=post_win)
            return

        try:
            wage_float = float(wage)
        except ValueError:
            messagebox.showwarning("Input Error", "Hourly wage must be a number!", parent=post_win)
            return

        try:
            conn = sqlite3.connect(DB_PATH)
            cursor = conn.cursor()

            insert_query = "INSERT INTO Jobs (title, company, hourly_wage, description) VALUES (?, ?, ?, ?)"
            cursor.execute(insert_query, (title, company, wage_float, desc))

            conn.commit()
            conn.close()

            messagebox.showinfo("Success", "Job listing posted successfully!", parent=post_win)
            post_win.destroy()

        except sqlite3.Error as e:
            messagebox.showerror("Database Error", f"Could not post job: {e}", parent=post_win)

    submit_btn = tk.Button(post_win, text="Post Job", command=submit_job, bg="lightgreen")
    submit_btn.pack(pady=20)

#Manage existing jobs part(admin only)
def open_manage_jobs():
    manage_win = tk.Toplevel()
    manage_win.title("Admin - Manage Existing Job Listings")
    manage_win.geometry("700x450")

    tk.Label(manage_win, text="Manage Job Listings", font=("Arial", 14, "bold")).pack(pady=10)

    columns = ("job_id", "title", "company", "wage", "desc")
    job_tree = ttk.Treeview(manage_win, columns=columns, show="headings", height=10)

    job_tree.heading("job_id", text="ID")
    job_tree.column("job_id", width=50, anchor="center")

    job_tree.heading("title", text="Job Title")
    job_tree.column("title", width=200)

    job_tree.heading("company", text="Company")
    job_tree.column("company", width=150)

    job_tree.heading("wage", text="Hourly Wage ($)")
    job_tree.column("wage", width=120, anchor="center")

    job_tree.heading("desc", text="Description")
    job_tree.column("desc", width=250)

    job_tree.pack(pady=10, padx=20, fill="both", expand=True)

    try:
        conn = sqlite3.connect(DB_PATH)
        cursor = conn.cursor()

        cursor.execute("SELECT job_id, title, company, hourly_wage, description FROM Jobs")
        records = cursor.fetchall()

        for row in records:
            job_tree.insert("", tk.END, values=row)

        conn.close()
    except sqlite3.Error as e:
        messagebox.showerror("Database Error", f"Could not load jobs: {e}")

#Function to make a selected job listing
    def delete_job():
        selected_item = job_tree.selection()

        if not selected_item:
            messagebox.showwarning("Selection Error", "Please select a job listing to delete.", parent=manage_win)
            return

        item_values = job_tree.item(selected_item, "values")

        selected_job_id = item_values[0]

        confirm = messagebox.askyesno("Confirm Deletion", f"Are you sure you want to delete the job listing '{item_values[1]}'?", parent=manage_win)

        if confirm:
            try:
                conn = sqlite3.connect(DB_PATH)
                cursor = conn.cursor()

                delete_query = "DELETE FROM Jobs WHERE job_id = ?"
                cursor.execute(delete_query, (selected_job_id,))

                conn.commit()
                conn.close()

                job_tree.delete(selected_item)

                messagebox.showinfo("Success", "Job listing deleted successfully!", parent=manage_win)

            except sqlite3.Error as e:
                messagebox.showerror("Database Error", f"Could not delete job: {e}", parent=manage_win)

    btn_delete = tk.Button(manage_win, text="Delete Selected Job",  bg="tomato", width=20, command=delete_job)
    btn_delete.pack(pady=10)

#My applications
def open_my_applications(current_user):
    app_win = tk.Toplevel()
    app_win.title("My Applications")
    app_win.geometry("600x400")

    tk.Label(app_win, text=f"{current_user}'s Applications", font=("Arial", 16, "bold")).pack(pady=10)

    columns = ("app_id", "job_title", "company", "status")
    app_tree = ttk.Treeview(app_win, columns=columns, show="headings", height=10)

    app_tree.heading("app_id", text="App ID")
    app_tree.column("app_id", width=80, anchor="center")

    app_tree.heading("job_title", text="Job Title")
    app_tree.column("job_title", width=180)

    app_tree.heading("company", text="Company")
    app_tree.column("company", width=150)

    app_tree.heading("status", text="App Status")
    app_tree.column("status", width=120, anchor="center")

    app_tree.pack(pady=10, padx=20, fill="both", expand=True)

    try:
        conn = sqlite3.connect(DB_PATH)
        cursor = conn.cursor()

        query = """
            SELECT Applications.app_id, Jobs.title, Jobs.company, Applications.status
            FROM Applications
            JOIN Jobs ON Applications.job_id = Jobs.job_id
            WHERE Applications.username = ?
        """
        cursor.execute(query, (current_user,))
        records = cursor.fetchall()

        for row in records:
            app_tree.insert("", tk.END, values=row)

        conn.close()
    except sqlite3.Error as e:
        messagebox.showerror("Database Error", f"Could not load applications: {e}")

#Browse jobs part
def open_browse_jobs(current_user):
    browse_win = tk.Toplevel()
    browse_win.title("Browse Casual Jobs")
    browse_win.geometry("700x450")
    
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

    def apply_to_job():
        selected_item = job_tree.selection()

        if not selected_item:
            messagebox.showwarning("Selection Error", "Please select a job listing to apply.", parent=browse_win)
            return

        item_values = job_tree.item(selected_item, "values")
        selected_job_id = item_values[0]
        job_title = item_values[1]

        try:
            conn = sqlite3.connect(DB_PATH)
            cursor = conn.cursor()

            check_query = "SELECT * FROM Applications WHERE username = ? AND job_id = ?"
            cursor.execute(check_query, (current_user, selected_job_id))
            existing_application = cursor.fetchone()

            if existing_application:
                messagebox.showinfo("Already Applied", f"You have already applied for '{job_title}'.", parent=browse_win)
            else:
                insert_query = "INSERT INTO Applications (username, job_id, status) VALUES (?, ?, 'Pending')"
                cursor.execute(insert_query, (current_user, selected_job_id))

                conn.commit()
                messagebox.showinfo("Application Submitted", f"Successfully applied for '{job_title}'.", parent=browse_win)

            conn.close()
        except sqlite3.Error as e:
            messagebox.showerror("Database Error", f"Could not apply to job: {e}", parent=browse_win)

    btn_apply = tk.Button(browse_win, text="Apply to Selected Job", command=apply_to_job, bg="lightgreen", width=25)
    btn_apply.pack(pady=10)

#Dashboard menu part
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
        
        btn_add = tk.Button(admin_frame, text="Post a New Casual Job", width=35, bg="lightgreen", command=open_post_job)
        btn_add.pack(pady=10)
        
        btn_manage = tk.Button(admin_frame, text="Manage Existing Job Listings", width=35, command=open_manage_jobs)
        btn_manage.pack(pady=10)
        
    else:
        user_frame = tk.LabelFrame(dashboard, text=" Job Seeker Menu ", padx=10, pady=10)
        user_frame.pack(pady=20, fill="both", expand=True, padx=20)
        
        btn_search = tk.Button(user_frame, text="Browse & Search Casual Jobs", width=35, bg="lightblue", command=lambda: open_browse_jobs(username))
        btn_search.pack(pady=10)
        
        btn_apps = tk.Button(user_frame, text="View My Applications", width=35, command=lambda: open_my_applications(username))
        btn_apps.pack(pady=10)

    def logout():
        dashboard.destroy()
        root.deiconify()
        username_entry.delete(0, tk.END)
        password_entry.delete(0, tk.END)

    btn_logout = tk.Button(dashboard, text="Logout", command=logout, fg="red")
    btn_logout.pack(pady=10)

#Login part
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