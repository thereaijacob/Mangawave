import sys
import json

from pathlib import Path
from PySide6.QtGui import QPixmap, QIcon
from PySide6.QtCore import Qt
from PySide6.QtWidgets import QApplication, QMainWindow, QLabel, QWidget, QVBoxLayout
from PIL import Image


class MainWindow(QMainWindow):
    def __init__(self, imagepath):
        super().__init__()
        self.setWindowTitle("Manga Flow")
        self.setWindowIcon(QIcon("examples/icon.png"))

        pixmap = QPixmap(str(imagepath))
        screen = QApplication.primaryScreen().availableGeometry()

        max_width = screen.width() * 0.85
        max_height = screen.height() * 0.85

        pixmap = pixmap.scaled(int(max_width), int(max_height),Qt.AspectRatioMode.KeepAspectRatio, Qt.TransformationMode.SmoothTransformation)

        label = QLabel(self)
        label.setPixmap(pixmap)
        label.setFixedSize(pixmap.size())

        centralWidget = QWidget()
        layout = QVBoxLayout(centralWidget)

        layout.addWidget(label, alignment=Qt.AlignmentFlag.AlignCenter)
        
        self.setCentralWidget(centralWidget)
        self.resize(screen.width() *90, screen.height() *90)


def test_reader(file_path):
    with open(file_path, "r", encoding="utf-8") as file:
        return json.load(file)    

jsonpath = Path("examples/test.json")  
data = test_reader(jsonpath)
imagepath = jsonpath.parent / data["image"] 

app = QApplication(sys.argv)
window = MainWindow(imagepath)
window.show()
app.exec()

