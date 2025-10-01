def get_all_authors(connection):
    cursor = connection.cursor()
    cursor.execute("SELECT * FROM authors")
    rows = cursor.fetchall()

    print("📚 Authors:")
    for row in rows:
        print(row)

def get_book_titles(connection):
    cursor = connection.cursor()
    cursor.execute("SELECT title FROM books")
    rows = cursor.fetchall()

    print("📖 Book Titles:")
    for row in rows:
        print(row[0])

def get_authors_by_nationality(connection, nationality):
    cursor = connection.cursor()
    cursor.execute(
        "SELECT name FROM authors WHERE nationality = ?",
        (nationality,)
    )
    rows = cursor.fetchall()

    print(f"👤 Authors from {nationality}:")
    for row in rows:
        print(row[0])

def update_user_email(connection, user_id, new_email):
    cursor = connection.cursor()
    cursor.execute(
        "UPDATE users SET email = ? WHERE id = ?",
        (new_email, user_id)
    )
    connection.commit()
    print(f"✅ User {user_id} email updated to {new_email}")

def update_book_title(connection, book_id, new_title):
    cursor = connection.cursor()
    cursor.execute(
        "UPDATE books SET title = ? WHERE id = ?",
        (new_title, book_id)
    )
    connection.commit()
    print(f"✅ Book {book_id} title updated to '{new_title}'")

def delete_user(connection, user_id):
    cursor = connection.cursor()
    cursor.execute("DELETE FROM users WHERE id = ?", (user_id,))
    connection.commit()
    print(f"🗑️ User {user_id} deleted")

def delete_book(connection, book_id):
    cursor = connection.cursor()
    cursor.execute("DELETE FROM books WHERE id = ?", (book_id,))
    connection.commit()
    print(f"🗑️ Book {book_id} deleted")
