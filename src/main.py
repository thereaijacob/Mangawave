import sys
import json
from pathlib import Path
from PySide6.QtGui import QPixmap
from PySide6.QtWidgets import QApplication, QMainWindow, QLabel
from PIL import Image


class MainWindow(QMainWindow):
    def __init__(self, imagepath):
        super().__init__()
        self.setWindowTitle("Manga Flow")
        label = QLabel(self)
        pixmap = QPixmap(str(imagepath))
        label.setPixmap(pixmap)
        self.setCentralWidget(label)
        self.resize(pixmap.width(), pixmap.height())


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

