import sys
from pathlib import Path

from PyQt6.QtCore import QSize
from PyQt6.QtSql import QSqlDatabase, QSqlTableModel
from PyQt6.QtWidgets import QApplication, QMainWindow, QTableView


class AboutSqlite3(QMainWindow):
    def __init__(self, db):
        super().__init__()

        self.table = QTableView()

        self.model = QSqlTableModel(self, db)
        self.model.setTable("clients")

        ok = self.model.select()

        print("Select:", ok)
        print("Rows:", self.model.rowCount())

        if self.model.lastError().isValid():
            print(self.model.lastError().text())

        self.table.setModel(self.model)

        self.setMinimumSize(QSize(600, 600))
        self.setCentralWidget(self.table)


if __name__ == "__main__":
    app = QApplication(sys.argv)

    db = QSqlDatabase.addDatabase("QSQLITE")

    db_path = Path(__file__).parent / "afzal.db"
    db.setDatabaseName(str(db_path))

    if not db.open():
        print(db.lastError().text())
        sys.exit()

    print("Tables:", db.tables())

    window = AboutSqlite3(db)
    window.show()

    sys.exit(app.exec())