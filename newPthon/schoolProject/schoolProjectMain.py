from pathlib import Path

from PyQt6.QtGui import QIntValidator,QStandardItem, QStandardItemModel

from newschoolsystem import Ui_Form
from PyQt6.QtWidgets import QApplication, QWidget, QApplication, QGridLayout, QTableView, QMessageBox, QPushButton
from PyQt6.QtSql import QSqlDatabase, QSqlTableModel, QSqlQuery
import sys



class MainWindow(QWidget):
    def __init__(self, db):
        super().__init__()

        self.db = db

        # Keep your existing GUI initialization here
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

        self.result_table = self.ui.tableView
        self.result_table.setSortingEnabled(False)

        self.button_list =self.ui.function_frame.findChildren(QPushButton)

        #intiliaze signal slot
        self.init_signal_slot()
        self.search_info()
        self.update_state_city()
        self.setup_table()


    def init_signal_slot(self):
        self.addBtn.clicked.connect(self.add_info)
        self.updateBtn.clicked.connect(self.update_info)
        self.selectBtn.clicked.connect(self.select_info)
        self.searchBtn.clicked.connect(self.search_info)
        self.clearBtn.clicked.connect(self.clear_form_info)
        self.removeBtn.clicked.connect(self.delete_info)

    def setup_table(self):
        self.model = QSqlTableModel(self,self.db)

        self.model.setTable("students")

        if not self.model.select():
            print("Model error:", self.model.lastError().text())
            return

        self.result_table.setModel(self.model)

        record = self.model.record()

        for column in range(record.count()):
            print(column, record.fieldName(column))

    def search_info(self):
        student_id = self.studentId.text().strip()

        if not student_id:
            QMessageBox.warning(
                self,
                "Search Error",
                "Please enter a Student ID."
            )
            return

        for row in range(self.model.rowCount()):
            item = self.model.item(row, 0)

            if item.text() == student_id:
                self.result_table.selectRow(row)
                self.result_table.scrollTo(
                    self.model.index(row, 0)
                )
                return

        QMessageBox.information(
            self,
            "Search Result",
            "Student not found."
        )
    def update_state_city(self):
        pass
    def add_info(self):
        def add_info(self):
            first_name = self.firstName.text().strip()
            last_name = self.lastName.text().strip()
            email = self.email.text().strip()
            state = self.state.text().strip()
            city = self.city.text().strip()

            if not all([first_name, last_name, email]):
                QMessageBox.warning(
                    self,
                    "Validation Error",
                    "Please fill in all required fields."
                )
                return

            record = self.model.record()

            record.setValue("first_name", first_name)
            record.setValue("last_name", last_name)
            record.setValue("state", state)
            record.setValue("city", city)
            record.setValue("email", email)

            # Let SQLite generate the ID
            record.setGenerated("id", False)

            if self.model.insertRecord(-1, record):
                self.model.select()
                self.clear_form_info()
                QMessageBox.information(
                    self,
                    "Success",
                    "Student added successfully!"
                )
            else:
                QMessageBox.warning(
                    self,
                    "Database Error",
                    self.model.lastError().text()
                )


    def clear_form_info(self):
        self.studentId.clear()
        self.firstName.clear()
        self.lastName.clear()
        self.email.clear()
        self.city.clear()
        self.state.clear()
    def update_info(self):

            selected_row = self.result_table.currentIndex().row()

            if selected_row < 0:
                QMessageBox.warning(
                    self,
                    "Update Error",
                    "Please select a student first."
                )
                return

            fields = [
                self.studentId,
                self.firstName,
                self.lastName,
                self.email,
                self.city,
                self.state
            ]

            if not all(field.text().strip() for field in fields[:4]):
                QMessageBox.warning(
                    self,
                    "Validation Error",
                    "Please fill in all required fields."
                )
                return

            for column, field in enumerate(fields):
                self.model.setData(
                    self.model.index(selected_row, column),
                    field.text().strip()
                )

            self.clear_form_info()

    def select_info(self):
        selected_row = self.result_table.currentIndex().row()

        if selected_row < 0:
            QMessageBox.warning(
                self,
                "Selection Error",
                "Please select a student first."
            )
            return

        self.studentId.setText(self.model.item(selected_row, 0).text())
        self.firstName.setText(self.model.item(selected_row, 1).text())
        self.lastName.setText(self.model.item(selected_row, 2).text())
        self.email.setText(self.model.item(selected_row, 3).text())
        self.city.setText(self.model.item(selected_row, 4).text())
        self.state.setText(self.model.item(selected_row, 5).text())

    def delete_info(self):
        selected_row = self.result_table.currentIndex().row()

        if selected_row < 0:
            QMessageBox.warning(
                self,
                "Delete Error",
                "Please select a student first."
            )
            return

        reply = QMessageBox.question(
            self,
            "Confirm Delete",
            "Are you sure you want to delete this student?",
            QMessageBox.StandardButton.Yes |
            QMessageBox.StandardButton.No
        )

        if reply == QMessageBox.StandardButton.Yes:
            self.model.removeRow(selected_row)
            self.clear_form_info()



if __name__ == "__main__":
    app = QApplication(sys.argv)

    db_path = Path(__file__).parent / "theschool.db"

    if not db_path.is_file():
        print("Database file not found:", db_path)
        sys.exit(1)

    db = QSqlDatabase.addDatabase("QSQLITE")
    db.setDatabaseName(str(db_path))

    if not db.open():
        print("Database error:", db.lastError().text())
        sys.exit(1)

    print("Database connected successfully!")
    print("Tables:", db.tables())

    window = MainWindow(db)
    window.show()

    sys.exit(app.exec())