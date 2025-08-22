import re
import sqlite3

from PyQt6.QtWidgets import QMessageBox

from db_auth import get_db_path


def is_valid_float(text):
    return re.fullmatch(r'^\d+(\.\d+)?$', text) is not None


def is_valid_int(text):
    return re.fullmatch(r'^\d+$', text) is not None


def add_product(parent, p_name, p_category, p_brand, p_desc, p_mrp, p_disc, p_stock):
    try:
        # Validate inputs before processing
        if not is_valid_float(p_mrp) or not is_valid_float(p_disc):
            QMessageBox.warning(parent, "Invalid Input", "MRP and Discount must be valid float numbers.")
            return

        if not is_valid_int(p_stock):
            QMessageBox.warning(parent, "Invalid Input", "Stock must be a valid integer.")
            return

        # Convert after validation
        p_mrp = float(p_mrp)
        p_disc = float(p_disc)
        p_stock = int(p_stock)

        p_sp = round(p_mrp - (p_disc * p_mrp * 0.01), 2)

        conn = sqlite3.connect(get_db_path())
        cur = conn.cursor()
        cur.execute("""
            CREATE TABLE IF NOT EXISTS products(
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT,
                category TEXT,
                brand TEXT,
                description TEXT,
                mrp REAL,
                discount REAL,
                selling_price REAL,
                stock INTEGER,
                rating REAL DEFAULT 0,
                quantity_purchased INTEGER DEFAULT 0
            )
        """)

        cur.execute("""INSERT INTO products(
            name, category, brand, description, mrp, discount, selling_price, stock) 
            VALUES (?, ?, ?, ?, ?, ?, ?, ?)""",
                    (p_name, p_category, p_brand, p_desc, p_mrp, p_disc, p_sp, p_stock))

        conn.commit()
        conn.close()

    except Exception as e:
        QMessageBox.warning(parent, 'Error', str(e))
