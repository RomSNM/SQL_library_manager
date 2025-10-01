import sqlite3

def reset_database():
    conn = sqlite3.connect("library.db")
    cursor = conn.cursor()

    # --- DROP existing tables ---
    cursor.execute("DROP TABLE IF EXISTS loans")
    cursor.execute("DROP TABLE IF EXISTS books")
    cursor.execute("DROP TABLE IF EXISTS users")
    cursor.execute("DROP TABLE IF EXISTS authors")

    # --- RECREATE tables with ON DELETE CASCADE ---
    cursor.execute("""
    CREATE TABLE authors (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL
    )
    """)

    cursor.execute("""
    CREATE TABLE users (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        email TEXT UNIQUE NOT NULL
    )
    """)

    cursor.execute("""
    CREATE TABLE books (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        title TEXT NOT NULL,
        author_id INTEGER NOT NULL,
        year INTEGER,
        FOREIGN KEY (author_id) REFERENCES authors(id) ON DELETE CASCADE
    )
    """)

    cursor.execute("""
    CREATE TABLE loans (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        user_id INTEGER NOT NULL,
        book_id INTEGER NOT NULL,
        loan_date TEXT NOT NULL,
        return_date TEXT,
        FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE,
        FOREIGN KEY (book_id) REFERENCES books(id) ON DELETE CASCADE
    )
    """)

    # --- INSERT sample data ---
    cursor.execute("INSERT INTO authors (name) VALUES (?)", ("George Orwell",))
    cursor.execute("INSERT INTO authors (name) VALUES (?)", ("J.K. Rowling",))

    cursor.execute("INSERT INTO books (title, author_id, year) VALUES (?, ?, ?)",
                   ("1984", 1, 1949))
    cursor.execute("INSERT INTO books (title, author_id, year) VALUES (?, ?, ?)",
                   ("Harry Potter", 2, 1997))

    cursor.execute("INSERT INTO users (name, email) VALUES (?, ?)",
                   ("Alice Johnson", "alice@example.com"))

    cursor.execute("INSERT INTO loans (user_id, book_id, loan_date) VALUES (?, ?, ?)",
                   (1, 1, "2025-09-29"))

    conn.commit()
    conn.close()

    print("✅ Database reset and sample data inserted successfully")

if __name__ == "__main__":
    reset_database()
