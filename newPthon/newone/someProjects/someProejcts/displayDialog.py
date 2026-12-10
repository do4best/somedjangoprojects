from PyQt6.QtWidgets import QPushButton, QDialog

from MainLayout import MainWindow,callmain

class DisplayDialog(MainWindow):
    def __init__(self):
        MainWindow.__init__(self)
        button = QPushButton("Click me")
        button.clicked.connect(self.showDialog)
        self.setCentralWidget(button)


    def showDialog(self,checked:bool)->None:
        print("Click ",checked)
        dlg = QDialog()
        dlg.setWindowTitle("Dialog")
        dlg.exec()


callmain(DisplayDialog)