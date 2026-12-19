from pathlib import Path

from PyQt6.QtCore import QSize
from PyQt6.QtGui import QStandardItemModel
from PyQt6.QtWidgets import QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout, QLineEdit, QTableView
from PyQt6.QtSql import QSqlDatabase, QSqlTableModel, QSqlQuery
import sys

db = QSqlDatabase.addDatabase('QSQLITE')
db.setDatabaseName(Path(__file__).parent.parent / 'QSqlDatabase.db')
db.open()


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.table = QTableView()
        self.model = QSqlTableModel()
        self.table.setModel(self.model)
        query = QSqlQuery(db=db)
        query.prepare("SELECT Name, Composer, Album.Title FROM Track"
                      "INNER JOIN Album ON Track.AlbumId = Album.AlbumId"
                      "WHERE Album.Title LIKE '%' || :album_title || '%'")
        query.bindValue(":album.title","Sinatra")
        query.exec()
        self.model.setQuery(query)
        self.setMinimumSize(QSize(1024, 600))
        self.setCentralWidget(self.table)



#
# class MainWindow(QMainWindow):
#     def __init__(self):
#         super().__init__()
#         container = QWidget()
#         layout_search = QHBoxLayout()
#         self.track = QLineEdit()
#         self.track.setPlaceholderText("Track")
#         self.track.textChanged.connect(self.update_query)
#
#         self.composer = QLineEdit()
#         self.composer.setPlaceholderText("Artist Name")
#         self.composer.textChanged.connect(self.update_query)
#
#         self.album = QLineEdit()
#         self.album.setPlaceholderText("Album Name")
#         self.album.textChanged.connect(self.update_query)
#
#         layout_search.addWidget(self.track)
#         layout_search.addWidget(self.composer)
#         layout_search.addWidget(self.album)
#
#         layout_view = QVBoxLayout()
#         layout_view.addLayout(self.table)
#         container.setLayout(layout_view)
#
