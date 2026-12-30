import sys

from PyQt6.QtWidgets import QWidget,QApplication

from shopproject import Ui_Form


class MainUi(QWidget):
    def __init__(self):
        super().__init__()
        self.ui = Ui_Form()
        self.ui.setupUi(self)



if __name__ == "__main__":
    app = QApplication(sys.argv)
    form = MainUi()
    form.show()
    sys.exit(app.exec())