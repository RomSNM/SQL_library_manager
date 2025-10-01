# 📚 Python + SQL Library Manager  

A simple **Library Management System** built with **Python (SQLite3)**.  
This project demonstrates how to:  
- Create and manage relational database tables  
- Insert, update, delete, and query data using Python functions  
- Use **foreign keys with cascading deletes**  
- Organize code into modular files  
- Provide a simple **command-line menu** for interaction  

---

## 🚀 Features
- **Authors** table with books linked by foreign keys  
- **Users** with unique email constraint  
- **Books** linked to authors  
- **Loans** linked to users and books  
- Cascading deletes: deleting an author removes their books and related loans  
- Reset script to rebuild database and insert sample data  

---

## 🗂️ Project Structure
```
SQL_library_manager/
│── main.py             # Menu-driven interface
│── reset_db.py         # Drops, recreates, and seeds the database
│── inserts.py          # Functions to insert new authors, users, books, loans
│── querying_data.py    # Functions to fetch data from the database
│── library.db          # SQLite database file (auto-created)
```
...
