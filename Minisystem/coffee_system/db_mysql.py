import mysql.connector


# =========================
# DATABASE CONNECTION
# =========================
def connect_db():
    try:
        conn = mysql.connector.connect(
            host="localhost",
            user="root",
            password="",
            database="coffee_db"
        )
        return conn
    except mysql.connector.Error as err:
        print("❌ Database connection error:", err)
        return None


# =========================
# GET MENU
# =========================
def get_menu():
    conn = connect_db()
    if conn is None:
        return []

    try:
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM menu")
        result = cursor.fetchall()
        return result

    except mysql.connector.Error as e:
        print("❌ GET MENU ERROR:", e)
        return []

    finally:
        if conn.is_connected():
            conn.close()


# =========================
# SAVE PER ITEM (transactions)
# =========================
def save_transaction(item_name, category, price, quantity, total, cash, change):
    conn = connect_db()
    if conn is None:
        return

    try:
        cursor = conn.cursor()

        sql = """
        INSERT INTO transactions
        (item_name, category, price, quantity, total, cash, change_amount)
        VALUES (%s, %s, %s, %s, %s, %s, %s)
        """

        values = (item_name, category, price, quantity, total, cash, change)

        cursor.execute(sql, values)
        conn.commit()

        print("✔ SAVED TO transactions:", item_name)

    except mysql.connector.Error as e:
        print("❌ transactions ERROR:", e)

    finally:
        if conn.is_connected():
            conn.close()


# =========================
# SAVE GROUPED ORDER (transactions1)
# =========================
def save_transaction1(transaction_id, items, total_amount, cash, change):
    conn = connect_db()
    if conn is None:
        return

    try:
        cursor = conn.cursor()

        sql = """
        INSERT INTO transactions1
        (transaction_id, items, total_amount, cash, change_amount)
        VALUES (%s, %s, %s, %s, %s)
        """

        values = (transaction_id, items, total_amount, cash, change)

        cursor.execute(sql, values)
        conn.commit()

        print("✔ SAVED TO transactions1:", transaction_id)

    except mysql.connector.Error as e:
        print("❌ transactions1 ERROR:", e)

    finally:
        if conn.is_connected():
            conn.close()