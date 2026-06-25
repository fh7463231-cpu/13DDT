import sqlite3

def setup_database():
    conn = sqlite3.connect('job_hub.db')
    cursor = conn.cursor()

    cursor.execute('''
        CREATE TABLE IF NOT EXISTS Users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT NOT NULL,
            password TEXT NOT NULL,
            role TEXT NOT NULL
        )
    ''')

    cursor.execute("SELECT * FROM Users WHERE username = 'admin'")
    if not cursor.fetchone():
        cursor.execute('''
            INSERT INTO Users (username, password, role)
            VALUES ('admin', '123456', 'Admin')
        ''')
        print("Admin account created successfully.")

    conn.commit()
    conn.close()
    print("Database setup complete!")

setup_database()