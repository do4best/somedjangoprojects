from pathlib import Path

from PyQt6.QtCore import QModelIndex
from soupsieve.css_types import Null

from thirdtry import Ui_MainWindow
from MyMain import *

base_dir = Path(__file__).resolve().parent.parent
sys.path.append(str(base_dir))
print(base_dir)


class MyThirdTry(QAbstractTableModel):
    def __init__(self, todos=None,*args, **kwargs):
        super().__init__( *args, **kwargs)
        self.todos = todos or []

    def data(self,index,role=Qt.ItemDataRole.DisplayRole):
        if role == Qt.ItemDataRole.DisplayRole:
             status,text = self.todos[index.row()][index.column()]
             return text
        return None

    def rowCount(self,parent=QModelIndex()):
        return len(self.todos)
    def columnCount(self,parent=QModelIndex()):
        return 1


class ThirdTry(Ui_MainWindow, MyMain):
    def __init__(self):
        super().__init__()
        self.setupUi(self)
        self.model = MyThirdTry()
        self.listView.setModel(self.model)
        self.addButton.clicked.connect(self.addData)
        self.deleteBtn.clicked.connect(self.removeData)
        self.completeBtn.clicked.connect(self.copyData)


    def addData(self):
        text = self.addEdit.text().strip()
        if text:
            row = len(self.model.todos)
            self.model.beginInsertRows(QModelIndex(), row, row)
            self.model.todos.append((False,text))
            self.model.endInsertRows()
            self.model.layoutChanged.emit()
            self.addEdit.clear()


    def removeData(self):
        indexes = self.listView.selectionModel().selectedIndexes()
        if indexes:
            row = indexes[0].row()
            self.model.beginRemoveRows(QModelIndex(), row, row)
            del self.model.todos[row]
            self.model.endRemoveRows()
            self.model.layoutChanged.emit()
            self.listView.clearSelection()
    def copyData(self):
        copyValue = self.listView.selectionModel().selectedIndexes()
        if copyValue:
            index = copyValue[0]
            row = index.row()
            status,text = self.model.todos[row]
            self.model.todos[row] = (True,text)
            print(self.model.todos)
            self.model.layoutChanged.emit(index,index)
            self.listView.clearSelection()






mymainrun(ThirdTry)