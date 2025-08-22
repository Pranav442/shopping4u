import sqlite3
import uuid
from datetime import datetime

from PyQt6.QtWidgets import QMessageBox, QWidget, QFileDialog
from fpdf import FPDF

from db_auth import get_db_path


class CartBilling(QWidget):
    def __init__(self, customer_id=None):
        super().__init__()
        self.unik_id = str(uuid.uuid4())
        self.customer_id = customer_id
        self.db_path = get_db_path()

    def create_cart(self):
        try:
            conn = sqlite3.connect(self.db_path)
            cursor = conn.cursor()
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS cart (
                    unique_id TEXT,
                    name TEXT,
                    brand TEXT,
                    price REAL,
                    quantity INTEGER,
                    total_price REAL
                )
            """)
            conn.commit()
            conn.close()
        except Exception as e:
            QMessageBox.information(self, 'DB Error', str(e))

    def remove_from_cart(self, product_name):
        try:
            conn = sqlite3.connect(self.db_path)
            cursor = conn.cursor()
            cursor.execute("DELETE FROM cart WHERE name = ? AND unique_id = ?", (product_name, self.unik_id))
            conn.commit()
            conn.close()
        except Exception as e:
            QMessageBox.information(self, 'DB Error', str(e))
            return

    def add_to_cart(self, name, brand, price, quantity):
        try:
            conn = sqlite3.connect(self.db_path)
            cursor = conn.cursor()
            cursor.execute("SELECT quantity FROM cart WHERE name = ? AND unique_id = ?", (name, self.unik_id))
            existing = cursor.fetchone()
            if existing:
                new_quantity = quantity + existing[0]
                new_total = price * new_quantity
                cursor.execute("UPDATE cart SET quantity = ?, total_price = ? WHERE name = ? AND unique_id = ?", (new_quantity, new_total, name, self.unik_id))
            else:
                total_price = price * quantity
                cursor.execute("INSERT INTO cart VALUES (?, ?, ?, ?, ?, ?)",
                           (self.unik_id, name, brand, price, quantity, total_price))
            conn.commit()
            conn.close()
        except Exception as e:
            QMessageBox.information(self, 'DB Error', str(e))

    def update_quantity(self, name, quantity):
        try:
            conn = sqlite3.connect(self.db_path)
            cursor = conn.cursor()
            cursor.execute("SELECT price FROM cart WHERE name = ? AND unique_id = ?", (name, self.unik_id))
            result = cursor.fetchone()
            if result:
                price = result[0]
                total_price = price * quantity
                cursor.execute("UPDATE cart SET quantity = ?, total_price = ? WHERE name = ? AND unique_id = ?",
                               (quantity, total_price, name, self.unik_id))
                conn.commit()
        except Exception as e:
            QMessageBox.information(self, 'DB Error', str(e))
        finally:
            if conn:
                conn.close()

    def empty_cart(self):
        try:
            conn = sqlite3.connect(self.db_path)
            cursor = conn.cursor()
            cursor.execute("DELETE FROM cart WHERE unique_id = ?", (self.unik_id,))
            conn.commit()
            conn.close()
        except Exception as e:
            QMessageBox.information(self, 'DB Error', str(e))

    def discount_coupon(self, code):
        try:
            conn = sqlite3.connect(self.db_path)
            cursor = conn.cursor()
            cursor.execute("SELECT * FROM coupons WHERE coupon_code = ?", (code,))
            code = cursor.fetchone()
            if code:
                self.discount_applied = code[1]
                self.required_amount = code[2]

        except Exception as e:
            QMessageBox.warning(self,"DB Error", str(e))
            return



    def billing(self, parent):
        if not self.customer_id:
            QMessageBox.information(self, 'Billing Error', 'Error in Billing, Try Again')
            return
        conn = None
        try:
            conn = sqlite3.connect(self.db_path)
            cursor = conn.cursor()

            cursor.execute("SELECT name,brand,price,quantity,total_price FROM cart WHERE unique_id = ?",
                           (self.unik_id,))
            cart_items = cursor.fetchall()

            if not cart_items:
                QMessageBox.information(self, 'Billing Error', 'Your cart is empty')
                return

            total_bill_amount = sum(item[4] for item in cart_items)

            cursor.execute("SELECT name, contact, address, balance, spent FROM customer WHERE customer_id = ?",
                           (self.customer_id,))
            customer_info = cursor.fetchone()

            if not customer_info:
                QMessageBox.information(self, 'Billing Error', 'Customer not found')
                return

            cust_name, cust_contact, cust_address, cust_balance, cust_spent = customer_info

            if cust_balance < total_bill_amount:
                QMessageBox.information(self, 'Payment Failed',
                                        f'Insufficient Balance\nCurrent Balance: {cust_balance:.2f}\nRequired Amount: {total_bill_amount:.2f}')
                return

            new_balance = float(cust_balance) - float(total_bill_amount)
            new_spent = float(cust_spent) + float(total_bill_amount)

            cursor.execute("UPDATE customer SET balance = ?, spent = ? WHERE customer_id = ?",
                           (new_balance, new_spent, self.customer_id))

            plist = []
            for item in cart_items:
                product_name = item[0]
                quantity_placed = item[3]
                cursor.execute("SELECT id, stock, quantity_purchased FROM products WHERE name = ?", (product_name,))
                product_list = cursor.fetchone()
                if product_list and product_list[1] >= quantity_placed:
                    cur_id, cur_stock, cur_sale = product_list
                    new_stock = int(cur_stock) - int(quantity_placed)
                    new_sale = int(cur_sale) + int(quantity_placed)
                    plist.append((new_stock, new_sale, cur_id))
                else:
                    conn.rollback()
                    QMessageBox.information(self, 'Billing Error', 'Insufficient Stock')
                    return

            for new_stock, new_sale, cur_id in plist:
                cursor.execute("UPDATE products SET stock = ?, quantity_purchased = ? WHERE id = ?", (new_stock, new_sale, cur_id))

            transaction_date = datetime.now().strftime('%Y-%m-%d %H:%M:%S')

            cursor.execute("""CREATE TABLE IF NOT EXISTS transactions (
                transaction_id INTEGER PRIMARY KEY AUTOINCREMENT,
                customer_id TEXT NOT NULL,
                transaction_date TEXT NOT NULL,
                total_amount REAL NOT NULL,
                FOREIGN KEY (customer_id) REFERENCES customer(customer_id)
                )
            """)
            cursor.execute("INSERT INTO transactions(customer_id, transaction_date, total_amount) VALUES (?, ?, ?)",
                           (self.customer_id, transaction_date, total_bill_amount))
            transaction_id = cursor.lastrowid

            conn.commit()

            pdf = FPDF()
            pdf.add_page()
            pdf.set_font('Arial', size=12)

            pdf.cell(200, 10, text="INVOICE", ln=True, align="C")
            pdf.ln(10)

            pdf.cell(0, 10, f"Invoice ID: {transaction_id}", ln=True)
            pdf.cell(0, 10, f"Transaction Date: {transaction_date}", ln=True)
            pdf.ln(5)

            pdf.cell(0, 10, "Customer Details", ln=True)
            pdf.cell(0, 10, f"Customer Name: {cust_name}", ln=True)
            pdf.cell(0, 10, f"Customer ID: {self.customer_id}", ln=True)
            pdf.cell(0, 10, f"Customer Contact: {cust_contact}", ln=True)
            pdf.cell(0, 10, f"Customer Address: {cust_address}", ln=True)
            pdf.ln(10)

            pdf.cell(0, 10, "Order Summary", ln=True)
            pdf.cell(40, 10, "Product", 1)
            pdf.cell(40, 10, "Brand", 1)
            pdf.cell(30, 10, "Price", 1)
            pdf.cell(30, 10, "Quantity", 1)
            pdf.cell(40, 10, "Total", 1, ln=True)

            for item in cart_items:
                name, brand, price_per, quantity, total_price = item
                pdf.cell(40, 10, str(name), 1)
                pdf.cell(40, 10, str(brand), 1)
                pdf.cell(30, 10, f"{price_per:.2f}", 1)
                pdf.cell(30, 10, f"{quantity}", 1)
                pdf.cell(40, 10, f"{total_price:.2f}", 1, ln=True)

            pdf.ln(10)
            pdf.cell(0, 10, f"Total Amount: {total_bill_amount:.2f}", ln=True, align="C")
            pdf.ln(10)
            pdf.cell(0, 10, "Thank You For Your Purchase", 1)

            file_path, _ = QFileDialog.getSaveFileName(parent, "Save Invoice",
                                                       f"invoice_{self.customer_id}_{transaction_id}.pdf",
                                                       "PDF Files (*.pdf);;All Files (*)")
            pdf_saved = False

            if file_path:
                try:
                    pdf.output(file_path)
                    pdf_saved = True
                except Exception as e:
                    QMessageBox.information(self, 'DB Error', f"Could not save invoice: {e}")

            reply = QMessageBox.question(self, 'Empty Cart', 'Do you want to Empty this Cart?',QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No)
            if reply == QMessageBox.StandardButton.Yes:
                self.empty_cart()

            if pdf_saved:
                QMessageBox.information(self, 'Success', 'Order Placed Successfully! PDF Saved')
                return
            else:
                QMessageBox.information(self, 'Success', 'Order Placed Successfully! PDF Saving Cancelled')

        except sqlite3.Error as e:
            if conn:
                conn.rollback()
            QMessageBox.information(self, 'Database Error', f'Error: {e}')
        except Exception as e:
            QMessageBox.information(self, 'Error', f'Error: {e}')
            return
        finally:
            if conn:
                conn.close()
