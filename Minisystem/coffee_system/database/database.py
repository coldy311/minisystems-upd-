import sqlite3

def connect_db():
    return sqlite3.connect("coffee.db")

def create_table():
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS menu (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT,
        price REAL,
        category TEXT
    )
    """)

    conn.commit()
    conn.close()

def insert_default_data():
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("SELECT COUNT(*) FROM menu")
    count = cursor.fetchone()[0]

    if count == 0:
        drinks = [
            # Coffee
            ("Espresso", 100, "Coffee"),
            ("Latte", 120, "Coffee"),
            ("Cappuccino", 130, "Coffee"),
            ("Mocha", 150, "Coffee"),
            ("Americano", 110, "Coffee"),

            # Milktea
            ("Classic Milk Tea", 90, "Milktea"),
            ("Wintermelon Milk Tea", 95, "Milktea"),
            ("Taro Milk Tea", 100, "Milktea"),
            ("Matcha Milk Tea", 110, "Milktea"),
            ("Chocolate Milk Tea", 105, "Milktea"),

            # Fruity
            ("Strawberry Juice", 80, "Fruity"),
            ("Mango Shake", 90, "Fruity"),
            ("Pineapple Juice", 85, "Fruity"),
            ("Lemon Iced Tea", 70, "Fruity"),
            ("Blueberry Smoothie", 95, "Fruity")
        ]

        cursor.executemany(
            "INSERT INTO menu (name, price, category) VALUES (?, ?, ?)",
            drinks
        )

    conn.commit()
    conn.close()

def get_menu():
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM menu")
    data = cursor.fetchall()

    conn.close()
    return data