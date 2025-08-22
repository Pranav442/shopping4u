import re
import sqlite3

import bcrypt
from PyQt6.QtWidgets import QMessageBox

from db_auth import get_db_path


def signup_staff(parent, name, staff_id, contact, role, staff_key, password):
    db_path = get_db_path()

    if len(password) < 8:
        QMessageBox.warning(parent, 'Error', 'Password must be at least 8 characters long.')
        return

    if role == 'Your Role':
        QMessageBox.warning(parent, 'Error', 'Choose a Valid Role')
        return

    if not name or not staff_id or not contact or not password:
        QMessageBox.warning(parent, 'Error', 'Please fill all fields')
        return

    if not re.fullmatch(r"\d{10}", contact):
        QMessageBox.warning(parent, 'Error', 'Invalid Contact Number')
        return

    if not re.fullmatch(r"^[a-zA-Z][a-zA-Z0-9_]*$", staff_id):
        QMessageBox.warning(parent, "Error",
                            "Invalid\nStaff ID must contain only letters, numbers and underscores and should start with an alphabetic character")
        return

    if not staff_key == 'yehkiskicompany':
        QMessageBox.warning(parent, 'Error', 'Not A Valid Key')
        return

    try:
        conn = sqlite3.connect(db_path)
        cursor = conn.cursor()
        cursor.execute(
            "CREATE TABLE IF NOT EXISTS staff(id integer primary key autoincrement, name text, staff_id text, contact int, role text, password text)")
        cursor.execute("SELECT * FROM staff WHERE staff_id = ?", (staff_id,))
        record = cursor.fetchone()
        if record:
            QMessageBox.warning(parent, 'Error', 'Staff ID Already Exists')
            return
        else:
            hashed_password = bcrypt.hashpw(password.encode('utf-8'), bcrypt.gensalt())
            cursor.execute("INSERT INTO staff(name, staff_id, contact, role, password) values (?, ?, ?, ?, ?)",
                           (name, staff_id, contact, role, hashed_password))
            conn.commit()
            QMessageBox.information(parent, "Success", "Staff ID Created Successfully")

    except Exception as e:
        QMessageBox.warning(parent, "Error", str(e))

    finally:
        conn.close()


def signup_customer(parent, name, customer_id, contact, address, balance, password):
    db_path = get_db_path()

    if not name or not customer_id or not contact or not password or not address or not balance:
        QMessageBox.warning(parent, 'Error', 'Please fill all fields')
        return

    if not re.fullmatch(r"\d{10}", contact):
        QMessageBox.warning(parent, 'Error', 'Invalid Contact Number')
        return

    if not re.fullmatch(r"^[a-zA-Z][a-zA-Z0-9_]*$", customer_id):
        QMessageBox.warning(parent, "Error",
                            "Invalid\nStaff ID must contain only letters, numbers and underscores and should start with an alphabetic character")
        return

    if not re.fullmatch(r"\d+(\.\d{1,2})?", balance):
        QMessageBox.warning(parent, 'Error', 'Invalid Balance Amount (use up to 2 decimal places)')
        return

    try:
        conn = sqlite3.connect(db_path)
        cursor = conn.cursor()
        cursor.execute(
            "CREATE TABLE IF NOT EXISTS customer(id integer primary key autoincrement, name text, customer_id text, contact int, address text, balance real, password text, spent real default 0)")
        cursor.execute("SELECT * FROM customer WHERE customer_id = ?", (customer_id,))
        record = cursor.fetchone()
        if record:
            QMessageBox.warning(parent, 'Error', 'Customer ID Already Exists')
            return
        else:
            hashed_password = bcrypt.hashpw(password.encode('utf-8'), bcrypt.gensalt())
            cursor.execute(
                "INSERT INTO customer(name, customer_id, contact, address, balance, password) values (?, ?, ?, ?, ?, ?)",
                (name, customer_id, contact, address, balance, hashed_password))
            conn.commit()
            QMessageBox.information(parent, "Success", "Customer ID Created Successfully")

    except Exception as e:
        QMessageBox.warning(parent, "Error", str(e))

    finally:
        conn.close()
