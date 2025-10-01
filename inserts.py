def insert_author(connection, name, nationality):
    cursor = connection.cursor()
    cursor.execute(
        "INSERT INTO authors (name, nationality) VALUES (?, ?)",
        (name, nationality)
    )
    connection.commit()
    print(f"✅ Author '{name}' added successfully")

def insert_book(connection, title, year, author_id):
    cursor = connection.cursor()
    cursor.execute(
        "INSERT INTO books (title, year, author_id) VALUES (?, ?, ?)",
        (title, year, author_id)
    )
    connection.commit()
    print(f"✅ Book '{title}' added successfully")

def insert_user(connection, name, email):
    cursor = connection.cursor()
    cursor.execute(
        "INSERT OR IGNORE INTO users (name, email) VALUES (?, ?)",
        (name, email)
    )
    connection.commit()
    print(f"✅ User '{name}' added successfully (or ignored if duplicate)")

def insert_loan(connection, user_id, book_id, loan_date, return_date=None):
    cursor = connection.cursor()
    cursor.execute(
        "INSERT INTO loans (user_id, book_id, loan_date, return_date) VALUES (?, ?, ?, ?)",
        (user_id, book_id, loan_date, return_date)
    )
    connection.commit()
    print(f"✅ Loan created: User {user_id} → Book {book_id}")
