import sys
from typing import Type

from PyQt6 import QtWidgets


class CustomDialog(QtWidgets.QDialog):
    def __init__(self,parent=None):
        super().__init__(parent)
        self.setWindowTitle("Custom Dialog")
        buttons = (QtWidgets.QDialogButtonBox.StandardButton.Ok | QtWidgets.QDialogButtonBox.StandardButton.Cancel | QtWidgets.QDialogButtonBox.StandardButton.SaveAll)
        self.buttonBox = QtWidgets.QDialogButtonBox(buttons)
        self.buttonBox.clicked.connect(self.clicked_btn)
        self.buttonBox.rejected.connect(self.reject)

        layout = QtWidgets.QVBoxLayout()
        message = QtWidgets.QLabel("Something happened is it OK?")
        layout.addWidget(message)
        layout.addWidget(self.buttonBox)
        self.setLayout(layout)

    def clicked_btn(self,s):
        print("Clicked",s)


        dlg = CustomDialog()
        if dlg.exec():
            print("Accepted")
        else:
            print("Rejected")

if __name__ == "__main__":
    app = QtWidgets.QApplication(sys.argv)
    dialog = CustomDialog()
    dialog.show()
    app.exec()