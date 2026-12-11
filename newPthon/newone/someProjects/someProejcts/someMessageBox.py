import sys

from PyQt6 import QtWidgets


class showMessageBox(QtWidgets.QMainWindow):
    def __init__(self):
        super().__init__()
        dlg = QtWidgets.QMessageBox()
        dlg.setWindowTitle("Nice to meet you")
        dlg.setText("Great to meet you")
        dlg.setInformativeText("Very important message")
        dlg.setStandardButtons(QtWidgets.QMessageBox.StandardButton.Cancel | QtWidgets.QMessageBox.StandardButton.Ok)
        dlg.setIcon(QtWidgets.QMessageBox.Icon.Information)
        button = dlg.exec()
        button = QtWidgets.QMessageBox.StandardButton(button)
        if button == QtWidgets.QMessageBox.StandardButton.Ok:
            print("ok")
        else:
            print("no")

if __name__ == "__main__":
    app = QtWidgets.QApplication(sys.argv)
    mywindow = showMessageBox()
    mywindow.show()
    app.exec()
