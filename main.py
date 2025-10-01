import sqlite3
from reset_db import reset_database
from database import create_connection, create_tables
from inserts import insert_author, insert_book, insert_user, insert_loan
from queries import get_all_authors, get_book_titles, get_authors_by_nationality, update_book_title, update_user_email, delete_book, delete_user

if __name__ == "__main__":
    conn = create_connection()
    create_tables(conn)

    # Insert sample data
    insert_author(conn, "George Orwell", "British")
    insert_book(conn, "1984", 1949, 1)

    insert_user(conn, "Alice Johnson", "alice@example.com")
    insert_loan(conn, 1, 1, "2025-09-29")

    # Query data
    get_all_authors(conn)
    get_book_titles(conn)
    get_authors_by_nationality(conn, "British")

    conn.close()

def main_menu():
    while True:
        print("\n📚 Library Manager")
        print("1. Show all authors")
        print("2. Show all users")
        print("3. Reset database")
        print("4. Exit")

        choice = input("Choose an option: ")

        if choice == "1":
            conn = sqlite3.connect("library.db")
            cursor = conn.cursor()
            cursor.execute("SELECT * FROM authors")
            authors = cursor.fetchall()
            conn.close()

            print("\n--- Authors ---")
            for a in authors:
                print(f"{a[0]} - {a[1]}")

        elif choice == "2":
            conn = sqlite3.connect("library.db")
            cursor = conn.cursor()
            cursor.execute("SELECT * FROM users")
            users = cursor.fetchall()
            conn.close()

            print("\n--- Users ---")
            for u in users:
                print(f"{u[0]} - {u[1]} ({u[2]})")

        elif choice == "3":
            confirm = input("⚠️ This will erase ALL data. Type YES to continue: ")
            if confirm.upper() == "YES":
                reset_database()
            else:
                print("❌ Reset canceled.")

        elif choice == "4":
            print("👋 Goodbye!")
            break

        else:
            print("Invalid option, try again.")

if __name__ == "__main__":
    main_menu()
