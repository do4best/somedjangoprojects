from MyMain import MyMain,mymainrun
from pathlib import Path
from myNew import *
from PyQt6.QtCore import QAbstractTableModel, Qt, QModelIndex
from PyQt6.QtGui import QImage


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
        def __init__(self):
            super().__init__()
            self.setupUi(self)
            self.model = NewTodoModel()
            self.listView.setModel(self.model)
            self.addtoDo.clicked.connect(self.addTodo)
            self.delBtn.clicked.connect(self.removeTodo)
            self.comBtn.clicked.connect(self.commitTodo)

        def addTodo(self):
            text = self.lineEdit.text().strip()
            if text:
                row = len(self.model.todos)
                self.model.beginInsertRows(QModelIndex(),row,row)
                self.model.todos.append((False,text))
                self.model.endInsertRows()
                self.model.layoutChanged.emit()
                self.lineEdit.clear()

        def removeTodo(self):
            indexes = self.listView.selectionModel().selectedIndexes()
            if indexes:
                row = indexes[0].row()
                self.model.beginRemoveRows(QModelIndex(),row,row)
                del self.model.todos[row]
                self.model.endRemoveRows()
                self.model.layoutChanged.emit()
                self.listView.clearSelection()
        def commitTodo(self):
            indexes = self.listView.selectionModel().selectedIndexes()
            if indexes:
                index = indexes[0]
                row = index.row()
                status,text = self.model.todos[row]
                self.model.todos[row] = (True,text)
                print(self.model.todos)
                self.model.dataChanged.emit(index,index)
                self.listView.clearSelection()


if __name__ == '__main__':
    mymainrun(NewTodos)

