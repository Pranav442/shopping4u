import sys

from PyQt6.QtCore import QSize, Qt
from PyQt6.QtGui import QIcon
from PyQt6.QtWidgets import QApplication, QWidget, QLineEdit, QVBoxLayout, QLabel, QPushButton, \
    QCommandLinkButton, QHBoxLayout, QFrame

from db_login import check_credentials, check_credentials_2
from qt_signup import CustomerSignupWindow, StaffSignupWindow


class StartWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.initUI()

    def initUI(self):
        self.setWindowTitle("Product Manager")
        self.setGeometry(100, 80, 900, 400)

        #The main Layout
        main_layout = QVBoxLayout(self)

        #Layou for Customer and Staff Login Part
        secondary_layout = QHBoxLayout()

        #To make visible separator For Staff and Customer
        separator = QFrame()
        separator.setFrameShape(QFrame.Shape.VLine)
        separator.setFrameShadow(QFrame.Shadow.Sunken)

        #Link for Signing Up
        new_user_link = QCommandLinkButton("New User?", "Click to Register...")
        new_user_link.clicked.connect(self.ask_signup)

        #Staff Login
        staff_layout = QVBoxLayout(self)
        staff_layout.setObjectName("staff_layout")

        staff_login_title = QLabel("Staff Log-In")
        staff_login_title.setObjectName('staff_login_title')
        staff_login_title.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.staff_username_entry = QLineEdit()
        self.staff_username_entry.setPlaceholderText("Staff ID")
        self.staff_username_entry.setObjectName("staff_username_entry")
        self.staff_username_entry.setMinimumSize(540, 70)
        self.staff_password_entry = QLineEdit()
        self.staff_password_entry.setPlaceholderText("Password")
        self.staff_password_entry.setObjectName("staff_password_entry")
        self.staff_password_entry.setEchoMode(QLineEdit.EchoMode.Password)
        self.staff_password_entry.setMinimumSize(540, 70)

        staff_layout.addWidget(staff_login_title)
        staff_layout.addSpacing(25)
        staff_layout.addWidget(self.staff_username_entry)
        staff_layout.addSpacing(25)
        staff_layout.addWidget(self.staff_password_entry)
        staff_layout.addSpacing(25)

        staff_login_button = QPushButton("Log-In")
        staff_login_button.setObjectName('staff_login_button')
        staff_login_button.clicked.connect(self.staff_login)
        staff_login_button.setMinimumSize(360, 60)
        staff_layout.addWidget(staff_login_button, alignment=Qt.AlignmentFlag.AlignHCenter)

        #Customer Login
        customer_layout = QVBoxLayout(self)

        customer_login_title = QLabel("Customer Log-In")
        customer_login_title.setObjectName("customer_login_title")
        customer_login_title.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.customer_username_entry = QLineEdit()
        self.customer_username_entry.setPlaceholderText("Customer ID")
        self.customer_username_entry.setObjectName("customer_username_entry")
        self.customer_username_entry.setMinimumSize(540, 70)
        self.customer_password_entry = QLineEdit()
        self.customer_password_entry.setPlaceholderText("Password")
        self.customer_password_entry.setObjectName("customer_password_entry")
        self.customer_password_entry.setEchoMode(QLineEdit.EchoMode.Password)
        self.customer_password_entry.setMinimumSize(540, 70)

        customer_layout.addWidget(customer_login_title)
        customer_layout.addSpacing(25)
        customer_layout.addWidget(self.customer_username_entry)
        customer_layout.addSpacing(25)
        customer_layout.addWidget(self.customer_password_entry)
        customer_layout.addSpacing(25)

        customer_login_button = QPushButton("Log-In")
        customer_login_button.clicked.connect(self.customer_login)
        customer_login_button.setObjectName('customer_login_button')
        customer_login_button.setMinimumSize(360, 60)
        customer_layout.addWidget(customer_login_button, alignment=Qt.AlignmentFlag.AlignHCenter)

        #Adding all layouts to Main Layout
        secondary_layout.addSpacing(15)
        secondary_layout.addLayout(staff_layout)
        secondary_layout.addSpacing(15)
        secondary_layout.addWidget(separator)
        secondary_layout.addSpacing(15)
        secondary_layout.addLayout(customer_layout)
        secondary_layout.addSpacing(15)

        main_layout.addLayout(secondary_layout)
        main_layout.addWidget(new_user_link)

        self.setStyleSheet("""
            QLabel#staff_login_title{
                font-size: 40px;
                font-weight: bold;
                font-family: 'Segoe UI';
            }
            QCommandLinkButton{
                font-size: 20px;
            }
            QLabel#customer_login_title{
                font-size: 40px;
                font-weight: bold;
                font-family: 'Segoe UI';
            }
            QLineEdit {
                font-family: 'Segoe UI';
                font-size: 38px;
                font-weight: bold;
                border: 2px solid black;
                border-radius: 20px;
                padding-left: 50px;
            }
            QPushButton#staff_login_button {
                border: 1px solid black;
                background-color: #218bff;
                border-radius: 30px;
                color: white;
                font-family: 'Segoe UI';
                font-size: 36px;
                font-weight: bold;
            }
            QPushButton#customer_login_button {
                border: 1px solid black;
                background-color: #ff9c42;
                border-radius: 30px;
                color: white;
                font-family: 'Segoe UI';
                font-size: 36px;
                font-weight: bold;
            }
            QPushButton#staff_login_button:pressed {
                background-color: #124c8c;
            }
        """)

    def ask_signup(self):
        self.signup_window = AskSignupWindow()
        self.signup_window.show()

    def staff_login(self):
        check_credentials(self, self.staff_username_entry.text(), self.staff_password_entry.text())

    def customer_login(self):
        check_credentials_2(self, self.customer_username_entry.text(), self.customer_password_entry.text())


class AskSignupWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Sign Up")
        self.setGeometry(300, 300, 450, 560)
        self.setStyleSheet("""
            QWidget {
                border-radius: 30px;
                font-family: 'Segoe UI';
            }
            QLabel {
                font-size: 36px;
                font-weight: bold;
                margin-bottom: 20px;
            }
            QPushButton {
                border-radius: 18px;
                font-size: 30px;
                font-weight: bold;
                text-align: center;
            }
            QPushButton#staff_button {
                background-color: #218bff;
                color: white;
            }
            QPushButton#customer_button {
                background-color: #ff9c42;
                color: white;
            }
            QPushButton#cancel_button {
                background-color: white;
                color: black;
                border: 2px solid #888;
            }
            QPushButton#staff_button:pressed {
                background-color: #124c8c;
            }
            QPushButton#customer_button:pressed {
                background-color: #804f21;
            }
            QPushButton#cancel_button:pressed {
                background-color: #808080;
            }
        """)

        self.signup_label = QLabel("Sign Up As")
        self.signup_label.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.staff_signup_button = QPushButton("  Staff")
        self.staff_signup_button.setObjectName("staff_button")
        self.staff_signup_button.setIcon(QIcon('staff_signup.png'))
        self.staff_signup_button.setIconSize(QSize(40, 40))
        self.staff_signup_button.setFixedSize(370, 90)
        self.staff_signup_button.clicked.connect(self.open_staff_signup)

        self.customer_signup_button = QPushButton("  Customer")
        self.customer_signup_button.setObjectName("customer_button")
        self.customer_signup_button.setIcon(QIcon('customer_signup.png'))
        self.customer_signup_button.setIconSize(QSize(40, 40))
        self.customer_signup_button.setFixedSize(370, 90)
        self.customer_signup_button.clicked.connect(self.open_customer_signup)

        self.cancel_signup_button = QPushButton("Cancel")
        self.cancel_signup_button.setObjectName("cancel_button")
        self.cancel_signup_button.setFixedSize(370, 90)
        self.cancel_signup_button.clicked.connect(self.close)

        layout = QVBoxLayout(self)
        layout.setSpacing(20)
        layout.setAlignment(Qt.AlignmentFlag.AlignVCenter)
        layout.addWidget(self.signup_label)
        layout.addWidget(self.staff_signup_button, alignment=Qt.AlignmentFlag.AlignHCenter)
        layout.addWidget(self.customer_signup_button, alignment=Qt.AlignmentFlag.AlignHCenter)
        layout.addWidget(self.cancel_signup_button, alignment=Qt.AlignmentFlag.AlignHCenter)

    def open_staff_signup(self):
        self.staff_window = StaffSignupWindow()
        self.staff_window.show()
        self.close()

    def open_customer_signup(self):
        self.customer_window = CustomerSignupWindow()
        self.customer_window.show()
        self.close()


if __name__ == '__main__':
    app = QApplication(sys.argv)
    window = StartWindow()
    window.show()
    app.exec()
