from pathlib import Path
from schoolsystem import Ui_Form
from PyQt6.QtWidgets import QApplication,QWidget,QApplication,QGridLayout,QTableView,QMessageBox
from PyQt6.QtSql import QSqlDatabase, QSqlTableModel, QSqlQuery
import sys

# db = QSqlDatabase.addDatabase('QSQLITE')
# db.setDatabaseName(Path(__file__).parent.parent / 'theschool.db')
# db.open()

class MainWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.ui = Ui_Form()
        self.ui.setupUi(self)

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec())