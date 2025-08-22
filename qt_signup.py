import sys

from PyQt6.QtCore import Qt
from PyQt6.QtWidgets import QApplication, QWidget, QVBoxLayout, QLabel, QLineEdit, QPushButton, QComboBox, \
    QListView, QMessageBox

from db_signup import signup_staff, signup_customer


class StaffSignupWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.initUI()

    def initUI(self):
        self.setWindowTitle("Staff Sign Up Window")
        self.move(300, 50)

        staff_main_layout = QVBoxLayout()
        staff_main_layout.setSpacing(20)
        staff_main_layout.setContentsMargins(20, 20, 20, 20)

        staff_signup_layout = QVBoxLayout()

        staff_layout_title = QLabel("Newly Registered\nStaff Sign Up Page")
        staff_layout_title.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.staff_name_signup_entry = QLineEdit()
        self.staff_name_signup_entry.setPlaceholderText("Name")
        self.staff_username_signup_entry = QLineEdit()
        self.staff_username_signup_entry.setPlaceholderText("Create Staff ID")
        self.staff_contact_signup_entry = QLineEdit()
        self.staff_contact_signup_entry.setPlaceholderText("Contact")
        self.staff_role_signup_entry = QComboBox()
        self.staff_role_signup_entry.setObjectName("staff_role_signup_entry")
        self.staff_role_signup_entry.setView(QListView())
        self.staff_role_signup_entry.addItems(["Your Role", "Role 1", "Role 2", "Role 3"])
        self.staff_key_signup_entry = QLineEdit()
        self.staff_key_signup_entry.setPlaceholderText("Staff Key")
        self.staff_password_signup_entry = QLineEdit()
        self.staff_password_signup_entry.setPlaceholderText("Password")
        self.staff_password_signup_entry.setEchoMode(QLineEdit.EchoMode.Password)
        self.staff_password_signup_reentry = QLineEdit()
        self.staff_password_signup_reentry.setPlaceholderText("Re-Enter Password")
        self.staff_password_signup_reentry.setEchoMode(QLineEdit.EchoMode.Password)

        self.staff_signup_button = QPushButton("Sign Up")
        self.staff_signup_button.clicked.connect(self.staff_register)
        self.staff_signup_button.setObjectName('staffsignupbutton')

        staff_signup_layout.addWidget(staff_layout_title)

        staff_signup_layout.addWidget(self.staff_name_signup_entry)
        staff_signup_layout.addWidget(self.staff_username_signup_entry)
        staff_signup_layout.addWidget(self.staff_contact_signup_entry)
        staff_signup_layout.addWidget(self.staff_role_signup_entry)
        staff_signup_layout.addWidget(self.staff_key_signup_entry)
        staff_signup_layout.addWidget(self.staff_password_signup_entry)
        staff_signup_layout.addWidget(self.staff_password_signup_reentry)

        staff_signup_layout.addWidget(self.staff_signup_button)

        staff_main_layout.addLayout(staff_signup_layout)
        self.setLayout(staff_main_layout)

        self.setStyleSheet("""
            QLabel {
                font-size: 28px;
                font-weight: bold;
                font-family: 'Segoe UI';
            }
            QLineEdit {
                border: 1px solid black;
                border-radius: 20px;
                min-width: 300px;
                min-height: 70px;
                font-size: 32px;
                font-weight: bold;
                font-family: 'Segoe UI';
                padding-left: 40px;
            }
            QComboBox {
                min-width: 300px;
                min-height: 50px;
                padding: 10px 40px;
                font-size: 36px;
                font-family: 'Segoe UI';
                color: #7f7f7f;
                background-color: white;
                border-radius: 20px;
                border: 1px solid black;
                font-weight: bold;
            }
            QComboBox::drop-down {
                width: 50px;
                height: 70px;
                border-left: 2px solid black;
                border-top-right-radius: 20px;
                border-bottom-right-radius: 20px;
                font-family: 'Segoe UI';
            }
            QComboBox::down-arrow {
                image: url(arrow_down.png);
                width: 30px;
                height: 30px;
            }
            QComboBox QAbstractItemView {
                font-size: 20px;
                color: black;
                padding: 10px;
                background-color: #ababab;
                border: 1px solid black;
                border-radius: 26px;
                outline: none;
            }
            QPushButton#staffsignupbutton {
                border: 1px solid black;
                border-radius: 35px;
                min-width: 300px;
                min-height: 70px;
                background-color: #218bff;
                color: white;
                font-size: 26px;
                font-weight: bold;
                font-family: 'Segoe UI';
            }
            QPushButton#staffsignupbutton:pressed {
                background-color: #124c8c;
            }
        """)

    def staff_register(self):
        name = self.staff_name_signup_entry.text()
        staff_id = self.staff_username_signup_entry.text()
        contact_number = self.staff_contact_signup_entry.text()
        role = self.staff_role_signup_entry.currentText()
        staff_key = self.staff_key_signup_entry.text()
        password = self.staff_password_signup_entry.text()
        reentry = self.staff_password_signup_reentry.text()

        if password == reentry:
            signup_staff(self, name, staff_id, contact_number, role, staff_key, password)
        else:
            QMessageBox.warning(self, "Warning", "Password do not match")


class CustomerSignupWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.initUI()

    def initUI(self):
        self.setWindowTitle("customer Sign Up Window")
        self.move(300, 50)

        customer_main_layout = QVBoxLayout()
        customer_main_layout.setSpacing(20)
        customer_main_layout.setContentsMargins(20, 20, 20, 20)

        customer_signup_layout = QVBoxLayout()

        customer_layout_title = QLabel("Register as New Customer")
        customer_layout_title.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.customer_name_signup_entry = QLineEdit()
        self.customer_name_signup_entry.setPlaceholderText("Name")
        self.customer_username_signup_entry = QLineEdit()
        self.customer_username_signup_entry.setPlaceholderText("Create Customer ID")
        self.customer_contact_signup_entry = QLineEdit()
        self.customer_contact_signup_entry.setPlaceholderText("Contact")
        self.customer_address_signup_entry = QLineEdit()
        self.customer_address_signup_entry.setPlaceholderText("Address")
        self.customer_balance_signup_entry = QLineEdit()
        self.customer_balance_signup_entry.setPlaceholderText("Balance")
        self.customer_password_signup_entry = QLineEdit()
        self.customer_password_signup_entry.setPlaceholderText("Password")
        self.customer_password_signup_entry.setEchoMode(QLineEdit.EchoMode.Password)
        self.customer_password_signup_reentry = QLineEdit()
        self.customer_password_signup_reentry.setPlaceholderText("Re-Enter Password")
        self.customer_password_signup_reentry.setEchoMode(QLineEdit.EchoMode.Password)

        customer_signup_button = QPushButton("Sign Up")
        customer_signup_button.clicked.connect(self.customer_registration)
        customer_signup_button.setObjectName('customersignupbutton')

        customer_signup_layout.addWidget(customer_layout_title)

        customer_signup_layout.addWidget(self.customer_name_signup_entry)
        customer_signup_layout.addWidget(self.customer_username_signup_entry)
        customer_signup_layout.addWidget(self.customer_contact_signup_entry)
        customer_signup_layout.addWidget(self.customer_address_signup_entry)
        customer_signup_layout.addWidget(self.customer_balance_signup_entry)
        customer_signup_layout.addWidget(self.customer_password_signup_entry)
        customer_signup_layout.addWidget(self.customer_password_signup_reentry)

        customer_signup_layout.addWidget(customer_signup_button)

        customer_main_layout.addLayout(customer_signup_layout)
        self.setLayout(customer_main_layout)

        self.setStyleSheet("""
            QLabel {
                font-size: 28px;
                font-weight: bold;
                font-family: 'Segoe UI';
            }
            QLineEdit {
                border: 1px solid black;
                border-radius: 20px;
                min-width: 300px;
                min-height: 70px;
                font-size: 32px;
                font-weight: bold;
                font-family: 'Segoe UI';
                padding-left: 40px;
            }
            QPushButton#customersignupbutton {
                border: 1px solid black;
                border-radius: 35px;
                min-width: 300px;
                min-height: 70px;
                background-color: #ff9c42;
                color: white;
                font-size: 26px;
                font-weight: bold;
                font-family: 'Segoe UI';
            }
            QPushButton#customersignupbutton:pressed {
                background-color: #804f21;
        """)

    def customer_registration(self):
        name = self.customer_name_signup_entry.text()
        username = self.customer_username_signup_entry.text()
        contact = self.customer_contact_signup_entry.text()
        address = self.customer_address_signup_entry.text()
        balance = self.customer_balance_signup_entry.text()
        password = self.customer_password_signup_entry.text()
        reentry = self.customer_password_signup_reentry.text()

        if password == reentry:
            signup_customer(self, name, username, contact, address, balance, password)
        else:
            QMessageBox.warning(self, 'Warning', 'Passwords do not match')
            return


if __name__ == '__main__':
    app = QApplication(sys.argv)
    app.setStyle("Fusion")
    window = CustomerSignupWindow()
    window.show()
    app.exec()
