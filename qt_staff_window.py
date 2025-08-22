import sqlite3
import sys

from PyQt6.QtCore import Qt
from PyQt6.QtGui import QStandardItemModel, QStandardItem, QBrush, QColor
from PyQt6.QtWidgets import QApplication, QMainWindow, QTableWidget, QTableWidgetItem, QLineEdit, \
    QComboBox, QPushButton, QFormLayout, QSplitter, QWidget, QVBoxLayout, QMessageBox, QTabWidget, \
    QHBoxLayout, QTextEdit, QLabel, QAbstractItemView

from db_auth import get_db_path
from product_list import add_product


class StaffWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.initUI()

    def initUI(self):
        self.setWindowTitle('Staff Window')

        layout = QVBoxLayout()
        # Create splitter
        splitter = QSplitter(Qt.Orientation.Horizontal)

        # Table widget (left side)
        self.table_widget = QTableWidget()
        self.table_widget.setColumnCount(11)
        self.table_widget.setHorizontalHeaderLabels([
            'PID', 'PName', 'Category', 'Brand', 'Description', 'MRP', 'Discount',
            'Selling Price', 'In Stock', 'Rating', 'Total Purchased'
        ])
        splitter.addWidget(self.table_widget)

        #Form Section
        form_widget = QWidget()
        form_widget.setObjectName("form_widget")
        form_layout = QVBoxLayout(form_widget)

        add_prod_widget = QWidget()
        add_prod_widget.setObjectName("add_prod_widget")
        add_prod_layout = QFormLayout(add_prod_widget)

        self.p_name = QLineEdit()
        self.p_name.setPlaceholderText('Product Name')
        self.p_category = QComboBox()
        self.p_category.addItems(['Category', 'Category 1', 'Category 2', 'Category 3'])
        self.p_brand = QComboBox()
        self.p_brand.setEditable(True)
        self.p_brand.addItem("Brand")

        self.p_description = QLineEdit()
        self.p_description.setPlaceholderText('Description')
        self.p_mrp = QLineEdit()
        self.p_mrp.setPlaceholderText('MRP')
        self.p_discount = QLineEdit()
        self.p_discount.setPlaceholderText('Discount')
        self.p_stock = QLineEdit()
        self.p_stock.setPlaceholderText('Stock')

        button_layout = QHBoxLayout()

        add_button = QPushButton("Add Product")
        add_button.clicked.connect(self.add_prod)
        add_button.setObjectName('add_button')
        remove_button = QPushButton("Remove Product")
        remove_button.clicked.connect(self.delete_prod)
        remove_button.setObjectName('remove_button')
        update_button = QPushButton("Update Product")
        update_button.clicked.connect(self.update_prod)
        update_button.setObjectName('update_button')

        add_prod_layout.addRow(self.p_name)
        add_prod_layout.addRow(self.p_category)
        add_prod_layout.addRow(self.p_brand)
        add_prod_layout.addRow(self.p_description)
        add_prod_layout.addRow(self.p_mrp)
        add_prod_layout.addRow(self.p_discount)
        add_prod_layout.addRow(self.p_stock)
        add_prod_layout.addRow('',add_button)
        add_prod_layout.setAlignment(add_button, Qt.AlignmentFlag.AlignHCenter)
        add_prod_layout.addRow('',remove_button)
        add_prod_layout.setAlignment(remove_button, Qt.AlignmentFlag.AlignHCenter)
        add_prod_layout.addRow('',update_button)
        add_prod_layout.setAlignment(update_button, Qt.AlignmentFlag.AlignHCenter)

        #CSV Section
        csv_section_widget = QWidget()
        csv_section_widget.setObjectName("csv_section_widget")
        csv_layout = QVBoxLayout(csv_section_widget)

        csv_label = QLabel('Enter Multiple Products as CSV')
        self.csv_widget = QTextEdit()
        csv_button = QPushButton('Add Products')
        csv_button.clicked.connect(self.products_by_csv)

        csv_layout.addWidget(csv_label)
        csv_layout.addWidget(self.csv_widget)
        csv_layout.addWidget(csv_button)
        csv_layout.setAlignment(csv_button, Qt.AlignmentFlag.AlignHCenter)

        form_layout.addWidget(add_prod_widget)
        form_layout.addWidget(csv_section_widget)

        splitter.addWidget(form_widget)
        layout.addWidget(splitter)
        # Set the splitter as the central widget
        self.setLayout(layout)
        self.load_prod()
        self.load_brands()

        self.setStyleSheet("""
            QWidget#add_prod_widget{
                background-color: #218bff;
                border-radius: 30px;
            }
            QWidget#csv_section_widget{
                background-color: #ff9c42;
                border-radius: 30px;
            }
            QLineEdit{
                border: 2px solid black;
                height: 35px;
                border-radius: 17px;
                font-size: 16px;
                font-family: inter;
                padding-left: 20px;
                color: black;
                background-color: #ff9c42;
                font-weight: bold;
            }
            QComboBox{
                border: 2px solid black;
                padding-left: 20px;
                height: 35px;
                border-radius: 17px;
                background-color: #ff9c42;
                font-size: 16px;
                font-family: inter;
                color: #7F4E21;
                font-weight: bold;
                
            }
            QComboBox::drop-down {
                width: 45px;
                background-color: #ffcc66;
                border-left: 2px solid black;
                border-top-right-radius: 15px;
                border-bottom-right-radius: 15px;
            }
            QComboBox::down-arrow {
                image: url(arrow_down.png);
                width: 40px;
            }
            QComboBox QAbstractItemView{
                background-color: #ff9c42;
                border-left: 2px solid black;
                border-radius: 15px;
                color: black;
                font-size: 12px;
            }
            QPushButton{
                border: 2px solid black;
                height: 35px;
                border-radius: 17px;
                max-width: 200px;
                min-width: 200px;
                border: 2px solid black;
                background-color: #a3e3c4;
                color: black;
                font-size: 16px;
                font-weight: bold;
                font-family: inter;
            }
            QPushButton:pressed{
                background-color: #4E6A5C;
                color: white;
            }
            QTextEdit{
                background-color: #D9D9D9;
                font-family: consolas;
                font-size: 12px;
                color: black;
                border: 1px solid black;
                border-radius: 15px;
            }
            QWidget#form_widget{
                border: 2px solid white;
                border-radius: 15px;
            }
            QTableWidget{
                font-size: 14px;
                border: 1px solid white;
            }
        """)

    def add_prod(self):
        pname = self.p_name.text()
        pcategory = self.p_category.currentText()
        pbrand = self.p_brand.currentText()
        pdescription = self.p_description.text()
        pmrp = self.p_mrp.text()
        pdiscount = self.p_discount.text()
        pstock = self.p_stock.text()
        add_product(self, pname, pcategory, pbrand, pdescription, pmrp, pdiscount, pstock)
        new_brand = self.p_brand.currentText().strip()
        if new_brand != "" and self.p_brand.findText(new_brand) == -1:
            self.p_brand.addItem(new_brand)
        self.load_prod()
        self.clear_form()
        QMessageBox.information(self, 'Success', 'Product Added Successfully')

    def load_prod(self):
        try:
            conn = sqlite3.connect(get_db_path())
            cur = conn.cursor()
            cur.execute("SELECT * FROM products")
            products = cur.fetchall()

            self.table_widget.clearContents()  # Clear existing table contents
            self.table_widget.setRowCount(0)  # Reset row count

            self.table_widget.setRowCount(len(products))
            for row, product in enumerate(products):
                for column, value in enumerate(product):
                    item = QTableWidgetItem(str(value))
                    item.setFlags(Qt.ItemFlag.ItemIsSelectable | Qt.ItemFlag.ItemIsEnabled)
                    self.table_widget.setItem(row, column, item)

            conn.close()
        except Exception as e:
            QMessageBox.warning(self, 'Database Error', str(e))

    def delete_prod(self):
        try:
            cur_row = self.table_widget.currentRow()
            if cur_row < 0 or cur_row >= self.table_widget.rowCount():
                return QMessageBox.warning(self, 'Error', 'No product selected!')

            prod_id = int(self.table_widget.item(cur_row, 0).text())

            choice = QMessageBox.question(self, 'Delete Product', 'Do you want to delete this product?',QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No)
            if choice == QMessageBox.StandardButton.Yes:
                conn = sqlite3.connect(get_db_path())
                cursor = conn.cursor()
                cursor.execute("DELETE FROM products WHERE id = ?", (prod_id,))
                conn.commit()
                conn.close()
                self.load_prod()
                QMessageBox.information(self, 'Deleted', 'Product Deleted Successfully')
        except Exception as e:
            QMessageBox.warning(self, 'Database Error', str(e))

    def update_prod(self):
        try:
            row = self.table_widget.currentRow()
            if row < 0 or row >= self.table_widget.rowCount():
                return QMessageBox.warning(self, 'Error', 'No product selected!')

            prod_id = int(self.table_widget.item(row, 0).text())

            existing_value = [self.table_widget.item(row, i).text() for i in range(11)]

            pname_in = self.p_name.text().strip()
            if pname_in != "":
                pname = pname_in
            else:
                pname = existing_value[1]

            category_in = self.p_category.currentText()
            if category_in != "Category":
                pcategory = category_in
            else:
                pcategory = existing_value[2]

            brand_in = self.p_brand.currentText().strip()
            if brand_in != "":
                brand = brand_in
            else:
                brand = existing_value[3]

            desc_in = self.p_description.text().strip()
            if desc_in != "":
                desc = desc_in
            else:
                desc = existing_value[4]

            mrp_in = self.p_mrp.text().strip()
            if mrp_in != "":
                mrp = mrp_in
            else:
                mrp = existing_value[5]

            discount_in = self.p_discount.text().strip()
            if discount_in != "":
                discount = discount_in
            else:
                discount = existing_value[6]

            stock_in = self.p_stock.text().strip()
            if stock_in != "":
                stock = stock_in
            else:
                stock = existing_value[8]

            try:
                sp = float(mrp) - (float(discount) * float(mrp) * 0.01)
            except ValueError:
                return QMessageBox.warning(self, 'Error', 'MRP/Discount must be a valid number')

            conn = sqlite3.connect(get_db_path())
            cursor = conn.cursor()
            cursor.execute(
                "UPDATE products SET name = ?, category = ?, brand = ?, description = ?, mrp = ?, discount = ?, selling_price = ?, stock = ? WHERE id = ?",
                (pname, pcategory, brand, desc, mrp, discount, sp, stock, prod_id))
            conn.commit()
            conn.close()

            self.load_prod()
            self.clear_form()
            return QMessageBox.information(self, 'Updated', 'Product Updated Successfully')

        except Exception as e:
            return QMessageBox.warning(self, 'Database Error', str(e))

    def clear_form(self):
        self.p_name.clear()
        self.p_category.setCurrentIndex(0)
        self.p_brand.setCurrentIndex(0)
        self.p_description.clear()
        self.p_discount.clear()
        self.p_mrp.clear()
        self.p_stock.clear()

    def load_brands(self):
        try:
            conn = sqlite3.connect(get_db_path())
            cursor = conn.cursor()
            cursor.execute("SELECT DISTINCT brand FROM products")
            brands = cursor.fetchall()
            for brandt in brands:
                brand = brandt[0]
                if brand and self.p_brand.findText(brand) == -1:
                    self.p_brand.addItem(brand)
            conn.close()
        except Exception as e:
            QMessageBox.warning(self, 'Database Error', str(e))

    def products_by_csv(self):
        product_data = self.csv_widget.toPlainText()
        list_data = product_data.split('\n')
        error = []
        success = 0
        for row_no, row in enumerate(list_data, start=1):
            data = row.strip().split(',')

            if len(data) != 7:
                error.append(f"Row {row_no}: Expected 7 fields, got {len(data)}")
                continue
            name, category, brand, desc, mrp, discount, stock = [field.strip() for field in data]

            if not name or not category or not brand or not mrp or not discount or not stock:
                error.append(f"Row {row_no}: Missing required fields")
                continue

            try:
                float_mrp = float(mrp)
                float_discount = float(discount)
                int_stock = int(stock)
            except ValueError:
                error.append(f"Row {row_no}: MRP/Discount/Stock must be a valid number")
                continue

            try:
                add_product(self, name, category, brand, desc, mrp, discount, stock)
                success += 1
            except Exception as e:
                error.append(f"Row {row_no}: Failed to add product {e}")
                continue

            summary = f"{success} products added successfully"
            if error:
                summary += f"\n{len(error)} errors occurred: \n" + "\n".join(error)

            QMessageBox.information(self, 'CSV Import Result', summary)
            self.load_prod()


class StaffWindow2(QWidget):
    def __init__(self):
        super().__init__()
        self.initUI()

    def initUI(self):

        layout = QHBoxLayout()

        self.table_widget = QTableWidget()
        self.table_widget.setColumnCount(4)
        self.table_widget.setHorizontalHeaderLabels(['ID', 'Name', 'Contact', 'Spent'])
        self.table_widget.setEditTriggers(QAbstractItemView.EditTrigger.NoEditTriggers)

        layout.addWidget(self.table_widget)
        self.remove_button = QPushButton('Remove Customer')
        self.remove_button.clicked.connect(self.remove_cust)

        form_layout = QFormLayout()
        self.coupon_code = QLineEdit()
        self.discount_applied = QLineEdit()
        self.required_amount = QLineEdit()
        self.add_coupon = QPushButton('Add Coupon to DB')
        self.add_coupon.clicked.connect(self.add_coupons)

        form_layout.addRow('Coupon Code', self.coupon_code)
        form_layout.addRow('Discount Applied', self.discount_applied)
        form_layout.addRow('Required Min Amount', self.required_amount)
        form_layout.addRow('Add', self.add_coupon)

        layout.addWidget(self.remove_button)
        layout.addLayout(form_layout)
        self.setLayout(layout)

        self.load_cust()

    def add_coupons(self):
        try:
            coupon_code = self.coupon_code.text()
            discount_applied = self.discount_applied.text()
            required_amount = self.required_amount.text()

            conn = sqlite3.connect(get_db_path())
            cursor = conn.cursor()
            cursor.execute("CREATE TABLE IF NOT EXISTS coupons (coupon_code text PRIMARY KEY, discount_applied real, required_amount real)")
            cursor.execute("INSERT INTO coupons(coupon_code, discount_applied, required_amount) values (?, ?, ?)", (coupon_code, discount_applied, required_amount))
            conn.commit()
            conn.close()
        except Exception as e:
            QMessageBox.warning(self, 'Database Error', str(e))
            return


    def load_cust(self):
        try:
            conn = sqlite3.connect(get_db_path())
            cur = conn.cursor()
            cur.execute("SELECT id,name,contact,spent FROM customer")
            customers = cur.fetchall()

            self.table_widget.setRowCount(len(customers))
            for row, customer in enumerate(customers):
                for column, value in enumerate(customer):
                    self.table_widget.setItem(row, column, QTableWidgetItem(str(value)))
        except Exception as e:
            QMessageBox.warning(self, 'Database Error', str(e))

    def remove_cust(self):
        try:
            cur_row = self.table_widget.currentRow()
            if cur_row < 0 or cur_row >= self.table_widget.rowCount():
                return QMessageBox.warning(self, 'Error', 'No Customer Selected!')

            cust_id = int(self.table_widget.item(cur_row, 0).text())

            choice = QMessageBox.question(self, 'Delete Product', 'Do you want to Remove this Customer?',QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No)
            if choice == QMessageBox.StandardButton.Yes:
                conn = sqlite3.connect(get_db_path())
                cursor = conn.cursor()
                cursor.execute("DELETE FROM customer WHERE id = ?", (cust_id,))
                conn.commit()
                conn.close()
                self.load_cust()
                QMessageBox.information(self, 'Deleted', 'Customer Removed Successfully')
        except Exception as e:
            QMessageBox.warning(self, 'Database Error', str(e))

class MainStaffWindow(QMainWindow):
    def __init__(self):
        super().__init__()

        self.setWindowTitle('Staff Window')

        tabs = QTabWidget()
        tabs.addTab(StaffWindow(), 'Products List')
        tabs.addTab(StaffWindow2(), 'Customers List')

        self.setCentralWidget(tabs)

if __name__ == '__main__':
    app = QApplication(sys.argv)
    window = MainStaffWindow()
    window.showMaximized()
    app.exec()
