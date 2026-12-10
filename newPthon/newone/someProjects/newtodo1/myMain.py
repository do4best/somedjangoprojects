from PyQt6.QtWidgets import QMainWindow, QApplication
import sys
from typing import Type
class MyMain(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setGeometry(300, 300, 300, 300)
        self.setWindowTitle("My first window")


def runMain(myname: Type[QMainWindow]) -> None:
    app = QApplication(sys.argv)
    app.setStyle("Fusion")
    myMain = myname()
    myMain.show()
    app.exec()
