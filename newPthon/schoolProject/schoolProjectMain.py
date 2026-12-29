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
        # self.search_info()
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
        self.model.setEditStrategy(
            QSqlTableModel.EditStrategy.OnManualSubmit
        )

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

        first_name = self.firstName.text().strip()
        last_name = self.lastName.text().strip()
        email = self.email.text().strip()

        if not all([first_name, last_name, email]):
            QMessageBox.warning(
                self,
                "Validation Error",
                "Please fill in all required fields."
            )
            return

        record = self.model.record(selected_row)

        record.setValue("first_name", first_name)
        record.setValue("last_name", last_name)
        record.setValue("state", self.state.text().strip())
        record.setValue("city", self.city.text().strip())
        record.setValue("email", email)

        if self.model.setRecord(selected_row, record):
            if self.model.submitAll():
                self.model.select()
                self.clear_form_info()

                QMessageBox.information(
                    self,
                    "Success",
                    "Student updated successfully!"
                )
            else:
                error = self.model.lastError().text()
                self.model.revertAll()
                QMessageBox.warning(self, "Database Error", error)
        else:
            QMessageBox.warning(
                self,
                "Database Error",
                self.model.lastError().text()
            )

    def select_info(self):
        selected_row = self.result_table.currentIndex().row()

        if selected_row < 0:
            QMessageBox.warning(
                self,
                "Selection Error",
                "Please select a student first."
            )
            return
        record = self.model.record(selected_row)

        self.studentId.setText(str(record.value("id")))
        self.firstName.setText(record.value("first_name") or "")
        self.lastName.setText(record.value("last_name") or "")
        self.state.setText(record.value("state") or "")
        self.city.setText(record.value("city") or "")
        self.email.setText(record.value("email") or "")

    def delete_info(self):

        # Get the row number of the currently selected student
        selected_row = self.result_table.currentIndex().row()

        # If no row is selected, display a warning and stop
        if selected_row < 0:
            QMessageBox.warning(
                self,
                "Delete Error",
                "Please select a student first."
            )
            return

        # Ask the user to confirm before deleting the record
        reply = QMessageBox.question(
            self,
            "Confirm Delete",
            "Are you sure you want to delete this student?",
            QMessageBox.StandardButton.Yes |
            QMessageBox.StandardButton.No
        )

        # Stop if the user chooses No or closes the dialog
        if reply != QMessageBox.StandardButton.Yes:
            return

        # Request deletion of the selected row from the model
        if not self.model.removeRow(selected_row):
            # Display the database error if deletion cannot be prepared
            QMessageBox.warning(
                self,
                "Database Error",
                self.model.lastError().text()
            )
            return

        # Submit the pending deletion to SQLite
        if self.model.submitAll():

            # Reload the table data from the database
            self.model.select()

            # Clear the student information fields
            self.clear_form_info()

            # Inform the user that deletion succeeded
            QMessageBox.information(
                self,
                "Success",
                "Student deleted successfully!"
            )

        else:
            # Save the error message before reverting changes
            error = self.model.lastError().text()

            # Cancel pending changes in the model
            self.model.revertAll()

            # Display the database error
            QMessageBox.warning(
                self,
                "Database Error",
                error
            )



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