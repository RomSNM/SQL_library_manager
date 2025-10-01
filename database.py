import sqlite3

def create_connection():
    connection = None
    try:
        connection = sqlite3.connect("library.db")
        print("✅ Connection to SQLite DB successful")
    except sqlite3.Error as e:
        print(f"❌ The error '{e}' occurred")
    return connection

def create_tables(connection):
    cursor = connection.cursor()

    # Authors table
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS authors (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        nationality TEXT
    )
    """)

    # Books table
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS books (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        title TEXT NOT NULL,
        year INTEGER,
        author_id INTEGER,
        FOREIGN KEY (author_id) REFERENCES authors (id)
    )
    """)

    # Users table
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS users (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        email TEXT UNIQUE
    )
    """)

    # Loans table
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS loans (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        user_id INTEGER,
        book_id INTEGER,
        loan_date TEXT,
        return_date TEXT,
        FOREIGN KEY (user_id) REFERENCES users (id),
        FOREIGN KEY (book_id) REFERENCES books (id)
    )
    """)

    connection.commit()
    print("✅ Tables created successfully")

