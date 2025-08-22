import sys
import os
from PyQt6.QtWidgets import QApplication, QDialog, QVBoxLayout
from PyQt6.QtWebEngineWidgets import QWebEngineView
from PyQt6.QtCore import QUrl

class MapDialog(QDialog):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Select Location")
        self.resize(800, 600)

        layout = QVBoxLayout(self)

        # Web view
        view = QWebEngineView()

        # Load map.html
        file_path = os.path.abspath("map.html")
        url = QUrl.fromLocalFile(file_path)
        view.load(url)

        layout.addWidget(view)
        self.setLayout(layout)

if __name__ == "__main__":
    app = QApplication(sys.argv)
    dlg = MapDialog()
    dlg.exec()
