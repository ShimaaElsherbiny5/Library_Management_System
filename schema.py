import sqlite3


def create_tables():
    conn = sqlite3.connect("library.db")
    cursor = conn.cursor()
    # ----------------------------Users table----------------------------
    cursor.execute(
        """
    CREATE TABLE IF NOT EXISTS users (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        username TEXT UNIQUE NOT NULL,
        phone TEXT UNIQUE NOT NULL,
        email TEXT UNIQUE NOT NULL,
        password TEXT NOT NULL,
        security_question TEXT NOT NULL,
        role TEXT NOT NULL CHECK(role IN ('admin', 'user'))
    )
    """
    )

    # ----------------------------Books table----------------------------
    cursor.execute(
        """
    CREATE TABLE IF NOT EXISTS books (
        book_id INTEGER PRIMARY KEY AUTOINCREMENT,
        title TEXT NOT NULL,
        author TEXT NOT NULL,
        publish_year INTEGER,
        category TEXT
    )
    """
    )

    # ----------------------------Borrowed Books table----------------------------
    cursor.execute(
        """
    CREATE TABLE IF NOT EXISTS borrowed_books (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        user_id INTEGER,
        book_id INTEGER,
        borrow_date TEXT,
        due_date TEXT,
        return_date TEXT,
        fine REAL DEFAULT 0,
        FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE,
        FOREIGN KEY (book_id) REFERENCES books(book_id) ON DELETE CASCADE
    )
    """
    )

    # ----------------------------Add Admins----------------------------
    admins = [
        ("admin123", "01559437234", "shimaaelsherbiny5s@gmail.com", "2005", "Red"),
        ("admin456", "01143430427", "ahmedtarek@gmail.com", "1234", "Blue"),
        ("admin789", "01145055479", "rawansamir@gmail.com", "adminpass", "Green"),
    ]

    for username, phone, email, password, question in admins:
        cursor.execute(
            "SELECT * FROM users WHERE username=? OR phone=? OR email=?",
            (username, phone, email),
        )
        if not cursor.fetchone():
            cursor.execute(
                """
            INSERT INTO users (username, phone, email, password, security_question, role) 
            VALUES (?, ?, ?, ?, ?, 'admin')
            """,
                (username, phone, email, password, question),
            )

    conn.commit()
    conn.close()
