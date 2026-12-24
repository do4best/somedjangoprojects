from pathlib import Path

from PyQt6.QtGui import QIntValidator

from schoolsystem import Ui_Form
from PyQt6.QtWidgets import QApplication, QWidget, QApplication, QGridLayout, QTableView, QMessageBox, QPushButton
from PyQt6.QtSql import QSqlDatabase, QSqlTableModel, QSqlQuery
import sys

db = QSqlDatabase.addDatabase('QSQLITE')
db.setDatabaseName(str(Path(__file__).parent.parent / 'theschool.db'))
if db.open():
    print("Database connected successfully!")
else:
    print("Connection failed:", db.lastError().text())

class MainWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.ui = Ui_Form()
        self.ui.setupUi(self)
        self.studentId = self.ui.student_id
        self.studentId.setValidator(QIntValidator(self))

        self.firstName = self.ui.first_name
        self.lastName = self.ui.last_name
        self.email = self.ui.email
        self.city = self.ui.city
        self.state = self.ui.state

        self.addBtn = self.ui.add_btn
        self.updateBtn = self.ui.update_btn
        self.selectBtn = self.ui.select_btn
        self.searchBtn = self.ui.search_btn
        self.clearBtn = self.ui.clear_btn
        self.removeBtn = self.ui.delete_btn

        self.result_table = self.ui.tableWidget
        self.result_table.setSortingEnabled(False)

        self.button_list =self.ui.function_frame.findChildren(QPushButton)

        #intiliaze signal slot
        self.init_signal_slot()
        self.search_info()
        self.update_state_city()


    def init_signal_slot(self):
        self.addBtn.clicked.connect(self.add_info)
        self.updateBtn.clicked.connect(self.update_info)
        self.selectBtn.clicked.connect(self.select_info)
        self.searchBtn.clicked.connect(self.search_info)
        self.clearBtn.clicked.connect(self.clear_form_info)
        self.removeBtn.clicked.connect(self.delete_info)
    def search_info(self):
        pass
    def update_state_city(self):
        pass
    def add_info(self):
        pass
    def clear_form_info(self):
        pass
    def update_info(self):
        pass
    def select_info(self):
        pass
    def delete_info(self):
        pass



if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec())