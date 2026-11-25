from pathlib import Path
from myNew import *
from PyQt6.QtCore import QAbstractTableModel, Qt, QModelIndex
from PyQt6.QtGui import QImage
from ..MyMain import MyMain,mymainrun

base_dir = Path(__file__).parent
tick = QImage(str(base_dir/'check.png'))
json_file = base_dir/'todos.json'

class NewTodoModel(QAbstractTableModel):
    def __init__(self, todos=None, *args, **kwargs):
        super().__init__( *args, **kwargs)
        self.todos = todos or []

    def data(self,index,role=Qt.ItemDataRole.DisplayRole):
            if role == Qt.ItemDataRole.DisplayRole:
                status,text = self.todos[index.row()]
                return text

            if role == Qt.ItemDataRole.DecorationRole:
                status,index = self.todos[index.row()]
                if status:
                    return tick

            return None

    def rowCount(self, parent=QModelIndex()):
        return len(self.todos)

    def columnCount(self, parent=QModelIndex()):
        return 1

class NewTodos(Ui_MainWindow,MyMain):