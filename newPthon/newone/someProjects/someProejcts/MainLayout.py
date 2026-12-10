from PyQt6.QtWidgets import QMainWindow, QApplication
import sys,random
from PyQt6.QtGui import QColor
class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Main Window")
        self.color = self.randomcolor()
        self.setStyleSheet(
            f"background-color: rgb({self.color.red()}, {self.color.green()}, {self.color.blue()});")


    def randomcolor(self)->QColor:
        return QColor(
            random.randint(0, 255),
            random.randint(0, 255),
            random.randint(0, 255)
        )

def callmain(great):
    app = QApplication(sys.argv)
    win = great()
    win.show()
    sys.exit(app.exec())





    def randomcolor(self):
        color = QColor(random.randint(0, 255), random.randint(0, 255), random.randint(0, 255))
        return color