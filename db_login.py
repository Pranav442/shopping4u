import sqlite3

import bcrypt
from PyQt6.QtWidgets import QMessageBox

from db_auth import get_db_path
from qt_customer_window import CustomerWindow
from qt_staff_window import MainStaffWindow


def check_credentials(parent, user_id, password):
    try:
        conn = sqlite3.connect(get_db_path())
        cursor = conn.cursor()

        cursor.execute("SELECT * FROM staff WHERE staff_id = ?", (user_id,))
        user_row = cursor.fetchone()
        stored_hashed_password = user_row[5]

        if user_row is None:
            msg = QMessageBox()
            msg.setText("Username not Found")
            msg.setWindowTitle("Error")
            msg.exec()
            return
        else:
            if bcrypt.checkpw(password.encode('utf-8'), stored_hashed_password):
                parent.staff_window = MainStaffWindow()
                parent.staff_window.showMaximized()
                parent.close()

            else:
                msg = QMessageBox()
                msg.setText("Password not Found")
                msg.setWindowTitle("Error")
                msg.exec()
    except Exception as e:
        QMessageBox.warning(parent, 'Error', str(e))
        return


def check_credentials_2(parent, customer_id, password):
    try:
        conn = sqlite3.connect(get_db_path())
        cursor = conn.cursor()

        cursor.execute("SELECT * FROM customer WHERE customer_id = ?", (customer_id,))
        user_row = cursor.fetchone()
        stored_hashed_password = user_row[6]

        if user_row is None:
            msg = QMessageBox()
            msg.setText("Username not Found")
            msg.setWindowTitle("Error")
            msg.exec()
            return
        else:
            if bcrypt.checkpw(password.encode('utf-8'), stored_hashed_password):
                parent.customer_window = CustomerWindow(customer_id)
                parent.customer_window.showMaximized()
                parent.close()

    except Exception as e:
        QMessageBox.warning(parent, 'Error', str(e))
