import sys

from PyQt6.QtWidgets import QApplication, QWidget, QVBoxLayout, QTextEdit, QPushButton


class DemoWindow(QWidget):
    def __init__(self):
        super().__init__()

        layout = QVBoxLayout()
        self.msg_box = QTextEdit()

        get_button = QPushButton('Get Data')
        get_button.clicked.connect(self.get_data)

        layout.addWidget(self.msg_box)
        layout.addWidget(get_button)

        self.setLayout(layout)

    def get_data(self):
        all_data = self.msg_box.toPlainText()
        list_data = all_data.split('\n')
        for row in list_data:
            data = row.strip().split(',')
            print(data)


app = QApplication(sys.argv)
window = DemoWindow()
window.show()
app.exec()
