from pathlib import Path
from PyQt6.QtWidgets import QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout, QLineEdit
from PyQt6.QtSql import QSqlDatabase
import sys

db = QSqlDatabase.addDatabase('QSQLITE')
db.setDatabaseName(Path(__file__).parent.parent / 'QSqlDatabase.db')
db.open()

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        container = QWidget()
        layout_search = QHBoxLayout()
        self.track = QLineEdit()
        self.track.setPlaceholderText("Track")
        self.track.textChanged.connect(self.update_query)

        self.composer = QLineEdit()
        self.composer.setPlaceholderText("Artist Name")
        self.composer.textChanged.connect(self.update_query)

        self.album = QLineEdit()
        self.album.setPlaceholderText("Album Name")
        self.album.textChanged.connect(self.update_query)

        layout_search.addWidget(self.track)
        layout_search.addWidget(self.composer)
        layout_search.addWidget(self.album)

        layout_view = QVBoxLayout()
        layout_view.addLayout(self.table)
        container.setLayout(layout_view)

