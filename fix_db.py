import sqlite3

DB_PATH = r"C:\Users\maggi\Desktop\13DDT\Job_finder.db"

def create_application_table():
    try:
        conn = sqlite3.connect(DB_PATH)
        cursor = conn.cursor()

        create_query = """
            CREATE TABLE IF NOT EXISTS applications (
                app_id INTEGER PRIMARY KEY AUTOINCREMENT,
                username TEXT,
                job_id INTEGER,
                status TEXT DEFAULT 'Pending'
            )
        """
        cursor.execute(create_query)
        conn.commit()
        conn.close()

        print("Applications table created successfully.")

    except sqlite3.Error as e:
        print(f"Error occurred: {e}")

create_application_table()