import sqlite3
from db_auth import get_db_path
from PyQt6.QtWidgets import QMessageBox


def load_all_products(parent,usage_type):
    try:
        if usage_type == 'staff':
            query = "SELECT * FROM products"

        else:
            query = "SELECT name,brand,description,discount,selling_price,stock FROM products"

        with sqlite3.connect(get_db_path()) as conn:
            cursor = conn.cursor()
            cursor.execute(query)
            return cursor.fetchall()

    except sqlite3.Error as e:
        return QMessageBox.warning(parent,"Database Error",e)

