from PyQt6.QtCore import Qt
from PyQt6.QtWidgets import QApplication, QVBoxLayout, QTableWidget, QAbstractItemView, QLineEdit, QPushButton, \
    QMainWindow, \
    QHBoxLayout, QLabel, QTabWidget, \
    QComboBox, QTableWidgetItem, QFormLayout, QWidget, QMessageBox, QDialog
import sys
from cart import *
from cart import CartBilling
from db_auth import get_db_path
import sqlite3


class ProductTab(QWidget):
    def __init__(self, customer_id, tabs_widget, billing_tab, shared_cart):
        super().__init__()
        self.db_path = get_db_path()
        self.cart = shared_cart
        self.tabs_widget = tabs_widget
        self.billing_tab = billing_tab

        main_layout = QHBoxLayout()

        self.product_table_widget = QTableWidget()
        self.product_table_widget.setColumnCount(6)
        self.product_table_widget.setHorizontalHeaderLabels(
            ['Name', 'Brand', 'Description', 'Discount', 'Price', 'Stock'])
        self.product_table_widget.setSelectionBehavior(QAbstractItemView.SelectionBehavior.SelectRows)
        self.product_table_widget.setMinimumWidth(600)

        button_layout = QVBoxLayout()
        self.cart_product_widget = QTableWidget()
        self.cart_product_widget.setColumnCount(4)
        self.cart_product_widget.setHorizontalHeaderLabels(['Name', 'Brand', 'Price', 'Quantity'])

        self.search_bar = QLineEdit()
        self.filter_bar = QComboBox()
        self.add_to_cart_button = QPushButton('Add To Cart')
        self.add_to_cart_button.clicked.connect(self.add_to_cart)
        self.add_to_cart_button.setMinimumHeight(50)
        self.remove_from_cart_button = QPushButton('Remove From Cart')
        self.remove_from_cart_button.clicked.connect(self.remove_from_cart)
        self.remove_from_cart_button.setMinimumHeight(50)
        self.place_order_button = QPushButton('Proceed to Order')
        self.place_order_button.clicked.connect(self.proceed_to_billing)
        self.place_order_button.setMinimumHeight(50)

        self.quantity_widget, self.quantity_label = self.create_add_quantity_widget()

        button_layout.addWidget(self.search_bar)
        button_layout.addWidget(self.filter_bar)
        button_layout.addWidget(self.quantity_widget)
        button_layout.addWidget(self.add_to_cart_button)
        button_layout.addWidget(self.remove_from_cart_button)
        button_layout.addWidget(self.place_order_button)

        main_layout.addWidget(self.product_table_widget)
        main_layout.addLayout(button_layout)
        main_layout.addWidget(self.cart_product_widget)

        self.load_prod()
        self.cart.create_cart()
        self.load_cart_display()
        self.setLayout(main_layout)

    def load_prod(self):
        try:
            conn = sqlite3.connect(self.db_path)
            cur = conn.cursor()
            cur.execute("SELECT name,brand,description,discount,selling_price,stock FROM products")
            products = cur.fetchall()

            self.product_table_widget.clearContents()  # Clear existing table contents
            self.product_table_widget.setRowCount(0)  # Reset row count

            self.product_table_widget.setRowCount(len(products))
            for row, product in enumerate(products):
                for column, value in enumerate(product):
                    item = QTableWidgetItem(str(value))
                    item.setFlags(Qt.ItemFlag.ItemIsSelectable | Qt.ItemFlag.ItemIsEnabled)
                    self.product_table_widget.setItem(row, column, item)

            conn.close()
        except Exception as e:
            QMessageBox.warning(self, 'Database Error', str(e))

    def add_to_cart(self):
        try:
            prod_row = self.product_table_widget.currentRow()
            if prod_row == -1:
                QMessageBox.warning(self, 'Selection Error', 'Please select a product to Add')
                return

            c_name = self.product_table_widget.item(prod_row, 0).text()
            c_brand = self.product_table_widget.item(prod_row, 1).text()
            c_price = float(self.product_table_widget.item(prod_row, 4).text())


            c_quantity = int(self.quantity_label.text())
            self.cart.add_to_cart(c_name, c_brand, c_price, c_quantity)
            self.load_cart_display()

        except Exception as e:
            QMessageBox.warning(self, 'Database Error', str(e))

    def load_cart_display(self):
        try:
            conn = sqlite3.connect(self.db_path)
            cur = conn.cursor()
            cur.execute("SELECT name,brand,price,quantity FROM cart WHERE unique_id = ?", (self.cart.unik_id,))
            cart_items = cur.fetchall()
            conn.close()

            self.cart_product_widget.clearContents()
            self.cart_product_widget.setRowCount(0)
            self.cart_product_widget.setRowCount(len(cart_items))

            for row, item in enumerate(cart_items):
                product_name = item[0]
                for col, value in enumerate(item):
                    if col == 3:
                        self.cart_product_widget.setCellWidget(row, col, self.quantity_label)
                    else:
                        self.cart_product_widget.setItem(row, col, QTableWidgetItem(str(value)))

        except Exception as e:
            QMessageBox.warning(self, 'Database Error', str(e))


    def create_add_quantity_widget(self, product_name=None, initial_value=1):
        widget = QWidget()
        widget.setMaximumHeight(50)
        layout = QHBoxLayout(widget)
        layout.setContentsMargins(0, 0, 0, 0)

        minus_btn = QPushButton("-")
        plus_btn = QPushButton("+")
        quantity_label = QLabel(str(initial_value))
        quantity_label.setAlignment(Qt.AlignmentFlag.AlignCenter)

        def increase():
            val = int(quantity_label.text()) + 1
            quantity_label.setText(str(val))
            self.update_cart_quantity(product_name, val)

        def decrease():
            val = int(quantity_label.text())
            if val > 1:
                new_val = val - 1
                quantity_label.setText(str(new_val))
                self.update_cart_quantity(product_name, new_val)

        plus_btn.clicked.connect(increase)
        minus_btn.clicked.connect(decrease)

        layout.addWidget(minus_btn)
        layout.addWidget(quantity_label)
        layout.addWidget(plus_btn)

        return widget, quantity_label

    def update_cart_quantity(self, product_name, quantity):
        self.cart.update_quantity(product_name, quantity)
        self.billing_tab.refresh_cart_display()

    def remove_from_cart(self):
        try:
            sel_rows = self.cart_product_widget.currentRow()

            product_name = self.cart_product_widget.item(sel_rows, 0).text()

            choice = QMessageBox.question(self, 'Remove from Cart', 'Remove selected item from cart?',
                                          QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No)
            if choice == QMessageBox.StandardButton.Yes:
                try:
                    self.cart.remove_from_cart(product_name)
                    self.load_cart_display()
                    QMessageBox.information(self, 'Removed', 'Item removed from cart.')
                except Exception as e:
                    QMessageBox.warning(self, 'Error', str(e))
                    return

        except Exception as e:
            QMessageBox.warning(self, 'Error', str(e))

    def proceed_to_billing(self):
        self.billing_tab.refresh_cart_display()
        self.tabs_widget.setCurrentIndex(1)


class BillingDetailWindow(QDialog):
    def __init__(self, parent=None):
        super().__init__(parent)

        layout = QVBoxLayout()

        form = QFormLayout()
        self.name = QLineEdit()
        self.contact = QLineEdit()
        self.address = QLineEdit()
        self.pincode = QLineEdit()

        self.discount_coupon = QLineEdit()

        self.coupon_label = QLabel("")
        apply_button = QPushButton("Apply Coupon")
        apply_button.clicked.connect()

        form.addRow("Full Name", self.name)
        form.addRow("Contact", self.contact)
        form.addRow("Full Address", self.address)
        form.addRow("Pincode", self.pincode)
        form.addRow("Discount Coupon", self.discount_coupon)


        self.QPushButton = QPushButton("Billing")

    def apply_coupon(self):
        try:
            coupon_code = self.discount_coupon.text()
            conn = sqlite3.connect(get_db_path())
            cursor = conn.cursor()
            cursor.execute("SELECT * FROM coupons WHERE coupon_code = ?", (coupon_code,))
            code = cursor.fetchone()
            _, self.discount, self.min_value = code
            
        except Exception as e:
            QMessageBox.warning(self,"DB Error",str(e))
            return


class BillingTab(QWidget):
    def __init__(self, customer_id, shared_cart):
        super().__init__()

        self.db_path = get_db_path()
        self.cart = shared_cart

        layout = QVBoxLayout()
        secondary_layout = QHBoxLayout()
        self.form = QFormLayout()

        self.table_cart = QTableWidget()
        self.table_cart.setEditTriggers(QAbstractItemView.EditTrigger.NoEditTriggers)

        self.generate_bill_button = QPushButton('Generate Bill')
        self.generate_bill_button.clicked.connect(self.generate_bill)

        billing_cname = QLineEdit()
        billing_cname.setPlaceholderText('Full Name')
        billing_ccontact = QLineEdit()
        billing_ccontact.setPlaceholderText('Contact Details')
        billing_caddress = QLineEdit()
        billing_caddress.setPlaceholderText('Full Address')

        discount = QLineEdit()
        discount.setPlaceholderText('Enter Discount Coupon Code')

        self.form.setSpacing(30)

        self.form.addRow(billing_cname)
        self.form.addRow(billing_ccontact)
        self.form.addRow(billing_caddress)
        self.form.addRow(discount)

        secondary_layout.addWidget(self.table_cart)
        secondary_layout.addLayout(self.form)
        layout.addLayout(secondary_layout)
        layout.addWidget(self.generate_bill_button)
        self.setLayout(layout)
        self.refresh_cart_display()


    def refresh_cart_display(self):
        try:
            conn = sqlite3.connect(self.db_path)
            cur = conn.cursor()
            cur.execute("SELECT name, brand, price, quantity, total_price FROM cart WHERE unique_id = ?",
                        (self.cart.unik_id,))
            products = cur.fetchall()
            conn.close()

            if products:
                self.table_cart.setRowCount(len(products))
                self.table_cart.setColumnCount(len(products[0]))
                self.table_cart.setHorizontalHeaderLabels(['Name', 'Brand', 'Price', 'Quantity', 'Total'])

                for row, product in enumerate(products):
                    for column, value in enumerate(product):
                        item = QTableWidgetItem(str(value))
                        self.table_cart.setItem(row, column, item)
            else:
                self.table_cart.setRowCount(0)
                self.table_cart.setColumnCount(5)
                self.table_cart.setHorizontalHeaderLabels(['Name', 'Brand', 'Price', 'Quantity', 'Total'])

        except Exception as e:
            QMessageBox.warning(self, 'Database Error', str(e))
            return

    def generate_bill(self):
        self.cart.billing(self)
        self.refresh_cart_display()


class CustomerWindow(QMainWindow):
    def __init__(self, customer_id):
        super().__init__()
        self.customer_id = customer_id

        self.setWindowTitle('Shopping Portal')
        self.tabs = QTabWidget()
        self.setCentralWidget(self.tabs)

        shared_cart = CartBilling(customer_id)

        self.billing_tab = BillingTab(customer_id, shared_cart)
        self.products_tab = ProductTab(customer_id, self.tabs, self.billing_tab, shared_cart)

        self.tabs.addTab(self.products_tab, 'Shop')
        self.tabs.addTab(self.billing_tab, 'Billing')

        self.tabs.currentChanged.connect(self.on_tab_change)

    def on_tab_change(self, index):
        if index == 0:
            self.products_tab.load_cart_display()
        elif index == 1:
            self.billing_tab.refresh_cart_display()


if __name__ == '__main__':
    app = QApplication(sys.argv)
    window = CustomerWindow()
    window.showMaximized()
    app.exec()