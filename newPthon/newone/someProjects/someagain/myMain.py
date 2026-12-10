from PyQt6.QtGui import QColor
from PyQt6.QtWidgets import QMainWindow, QApplication
import sys,random

class MyMain(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setGeometry(300, 300, 300, 300)
        self.setWindowTitle("My first window")


def runMain(myname):
    app = QApplication(sys.argv)
    app.setStyle("Fusion")
    myMain = myname()
    myMain.show()
    app.exec()

def randomColor(self):
    color = QColor(random.randint(0, 255), random.randint(0, 255), random.randint(0, 255))
