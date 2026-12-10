from pathlib import Path
from PyQt6.QtWidgets import QApplication
from PyQt6.QtSql import QSqlDatabase
import sys

app = QApplication(sys.argv)

db_path = Path(__file__).parent / "afzal.db"

print("Path:", db_path)
print("Exists:", db_path.exists())

db = QSqlDatabase.addDatabase("QSQLITE")
db.setDatabaseName(str(db_path))

opened = db.open()

print("Opened:", opened)
print(db.tables())
if not opened:
    print("Error:", db.lastError().text())