import sqlite3

DB_NAME = "factoryflow.db"


# Database connection
def get_connection():
    conn = sqlite3.connect(DB_NAME)
    return conn


# Create database tables
def init_db():

    conn = get_connection()
    cursor = conn.cursor()

    # Products table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS products (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL
        )
    """)

    # Inventory table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS inventory (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            item_name TEXT NOT NULL,
            quantity REAL NOT NULL,
            unit TEXT NOT NULL
        )
    """)

    # Orders table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS orders (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            customer TEXT,
            state TEXT,
            quantity INTEGER,
            status TEXT
        )
    """)

    # Invoices table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS invoices (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            invoice_number TEXT,
            amount REAL
        )
    """)

    # Payments table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS payments (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            amount REAL,
            payment_date TEXT
        )
    """)

    # Audit log table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS audit_logs (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            action TEXT,
            details TEXT
        )
    """)

    # Insert default inventory only once
    cursor.execute("SELECT COUNT(*) FROM inventory")

    if cursor.fetchone()[0] == 0:

        items = [
            ("Flour", 100, "kg"),
            ("Oil", 30, "litres"),
            ("Spice", 5, "kg"),
            ("Pouches", 500, "pieces"),
            ("Cartons", 30, "pieces"),
            ("Murukku", 50, "packets")
        ]

        cursor.executemany("""
            INSERT INTO inventory (item_name, quantity, unit)
            VALUES (?, ?, ?)
        """, items)

    # Insert default product
    cursor.execute("SELECT COUNT(*) FROM products")

    if cursor.fetchone()[0] == 0:
        cursor.execute(
            "INSERT INTO products (name) VALUES (?)",
            ("Murukku",)
        )

    conn.commit()
    conn.close()


# Get available stock
def get_stock(item_name):

    conn = get_connection()

    result = conn.execute("""
        SELECT quantity
        FROM inventory
        WHERE item_name = ?
    """, (item_name,)).fetchone()

    conn.close()

    return result[0] if result else 0
