import sqlite3
from schema import create_tables
from datetime import datetime, timedelta

# Ensure the database and tables are created
create_tables()

DB_NAME = "library.db"

# ------------------- User Functions ------------------- #


def create_user(username, phone, email, password, security_q, role="user"):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    try:
        cursor.execute(
            "INSERT INTO users (username, phone, email, password, security_question, role) VALUES (?, ?, ?, ?, ?, ?)",
            (username, phone, email, password, security_q, role),
        )
        conn.commit()
        return True
    except sqlite3.IntegrityError as e:
        return f"Integrity Error: {str(e)}"
    finally:
        conn.close()


def verify_login(username, password):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute(
        "SELECT role FROM users WHERE username=? AND password=?", (username, password)
    )
    result = cursor.fetchone()
    conn.close()
    return result[0] if result else None


def get_password_by_security(username, security_q):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute(
        "SELECT password FROM users WHERE username=? AND security_question=?",
        (username, security_q),
    )
    result = cursor.fetchone()
    conn.close()
    return result[0] if result else None


def get_user_id(username):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute("SELECT id FROM users WHERE username=?", (username,))
    result = cursor.fetchone()
    conn.close()
    return result[0] if result else None


def get_username(user_id):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute("SELECT username FROM users WHERE id=?", (user_id,))
    result = cursor.fetchone()
    conn.close()
    return result[0] if result else None


def user_exists(username):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute("SELECT id FROM users WHERE username=?", (username,))
    result = cursor.fetchone()
    conn.close()
    return result is not None


def email_exists(email):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute("SELECT id FROM users WHERE email=?", (email,))
    result = cursor.fetchone()
    conn.close()
    return result is not None


def phone_exists(phone):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute("SELECT id FROM users WHERE phone=?", (phone,))
    result = cursor.fetchone()
    conn.close()
    return result is not None


# ------------------- Book Functions ------------------- #


def add_book(title, author, year, category):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO books (title, author, publish_year, category) VALUES (?, ?, ?, ?)",
        (title, author, year, category),
    )
    conn.commit()
    new_id = cursor.lastrowid
    conn.close()
    return new_id


def update_book(book_id, title, author, year, category):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute(
        "UPDATE books SET title=?, author=?, publish_year=?, category=? WHERE book_id=?",
        (title, author, year, category, book_id),
    )
    conn.commit()
    conn.close()


def delete_book(book_id):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute("DELETE FROM books WHERE book_id=?", (book_id,))
    conn.commit()
    conn.close()


def search_books_by_title_or_id_or_author(query):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute(
        "SELECT * FROM books WHERE title LIKE ? OR book_id LIKE ? OR author LIKE ?",
        (f"%{query}%", f"%{query}%", f"%{query}%"),
    )
    result = cursor.fetchall()
    conn.close()
    return result


def get_all_books():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM books")
    result = cursor.fetchall()
    conn.close()
    return result


def get_book_by_id(book_id):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM books WHERE book_id=?", (book_id,))
    result = cursor.fetchone()
    conn.close()
    return result


def get_bookID_by_title(title):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute("SELECT book_id FROM books WHERE title=?", (title,))
    result = cursor.fetchone()
    conn.close()
    return result[0] if result else None


# ------------------- Borrow Functions ------------------- #


def borrow_book(user_id, book_id):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    borrow_date = datetime.now().date()
    due_date = borrow_date + timedelta(days=7)  # 7 days duration
    cursor.execute(
        "INSERT INTO borrowed_books (user_id, book_id, borrow_date, due_date) VALUES (?, ?, ?, ?)",
        (user_id, book_id, str(borrow_date), str(due_date)),
    )
    conn.commit()
    conn.close()


def return_book(user_id, book_id):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    return_date = datetime.now().date()

    cursor.execute(
        """
        SELECT id, due_date FROM borrowed_books 
        WHERE user_id=? AND book_id=? AND return_date IS NULL
        ORDER BY borrow_date DESC LIMIT 1
    """,
        (user_id, book_id),
    )

    row = cursor.fetchone()
    if row:
        record_id, due = row
        due_date = datetime.strptime(due, "%Y-%m-%d").date()
        fine = max(0, (return_date - due_date).days * 5)
        cursor.execute(
            "UPDATE borrowed_books SET return_date=?, fine=? WHERE id=?",
            (str(return_date), fine, record_id),
        )
        conn.commit()
    conn.close()


def get_books_with_status():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute(
        """
        SELECT 
            b.book_id,
            b.title,
            b.author,
            b.publish_year,
            b.category,
            CASE 
                WHEN EXISTS (
                    SELECT 1 FROM borrowed_books bb 
                    WHERE bb.book_id = b.book_id AND bb.return_date IS NULL
                )
                THEN 'Borrowed'
                ELSE 'Available'
            END as status
        FROM books b
    """
    )
    result = cursor.fetchall()
    conn.close()
    return result


def get_user_borrowed_books(user_id):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute(
        """
    SELECT b.title, b.author, b.publish_year, b.category, bb.borrow_date, bb.due_date, bb.return_date, bb.fine 
    FROM books b 
    JOIN borrowed_books bb ON b.book_id = bb.book_id 
    WHERE bb.user_id=?""",
        (user_id,),
    )
    result = cursor.fetchall()
    conn.close()
    return result


def is_book_available(book_id):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute(
        """
        SELECT COUNT(*) FROM borrowed_books 
        WHERE book_id=? AND return_date IS NULL
    """,
        (book_id,),
    )
    result = cursor.fetchone()[0]
    conn.close()
    return result == 0


def is_book_borrowed_by_user(user_id, book_id):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute(
        """
        SELECT COUNT(*) FROM borrowed_books 
        WHERE user_id=? AND book_id=? AND return_date IS NULL
    """,
        (user_id, book_id),
    )
    result = cursor.fetchone()[0]
    conn.close()
    return result > 0


def get_current_borrowed_books():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute(
        """
        SELECT u.username, b.title, bb.borrow_date, bb.due_date
        FROM borrowed_books bb
        JOIN users u ON bb.user_id = u.id
        JOIN books b ON bb.book_id = b.book_id
        WHERE bb.return_date IS NULL
    """
    )
    result = cursor.fetchall()
    conn.close()
    return result


def get_overdue_books():
    today = datetime.now().date()
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute(
        """
        SELECT u.username, b.title, bb.borrow_date, bb.due_date
        FROM borrowed_books bb
        JOIN users u ON bb.user_id = u.id
        JOIN books b ON bb.book_id = b.book_id
        WHERE bb.return_date IS NULL AND bb.due_date < ?
    """,
        (str(today),),
    )
    result = cursor.fetchall()
    conn.close()
    return result


# ------------------- Statistics Function ------------------- #


def get_statistics():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("SELECT COUNT(*) FROM books")
    total_books = cursor.fetchone()[0]

    cursor.execute("SELECT COUNT(*) FROM borrowed_books WHERE return_date IS NULL")
    borrowed = cursor.fetchone()[0]

    available = total_books - borrowed

    cursor.execute("SELECT COUNT(*) FROM users WHERE role='user'")
    users_count = cursor.fetchone()[0]

    cursor.execute(
        """
        SELECT COUNT(*) FROM borrowed_books 
        WHERE return_date IS NULL AND due_date < ?
    """,
        (str(datetime.now().date()),),
    )
    overdue = cursor.fetchone()[0]

    conn.close()
    return {
        "total_books": total_books,
        "borrowed": borrowed,
        "available": available,
        "users": users_count,
        "overdue": overdue,
    }
