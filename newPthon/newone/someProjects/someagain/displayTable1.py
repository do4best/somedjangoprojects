from myMain import MyMain,runMain
from PyQt6.QtCore import QAbstractTableModel, Qt, QModelIndex
from PyQt6.QtWidgets import QTableView


class TableModel(QAbstractTableModel):
    def __init__(self, data):
        super().__init__()
        self._data =data

    def data(self, index, role=Qt.ItemDataRole.DisplayRole):
        if not index.isValid():
         return None

        if role == Qt.ItemDataRole.DisplayRole:
         return str(self._data[index.row()][index.column()])

        return None

    def rowCount(self,parent=QModelIndex()):
        return len(self._data)
    def columnCount(self,parent=QModelIndex()):
        return len(self._data[0])



class TableView(MyMain):
    def __init__(self):
        super().__init__()
        self.table = QTableView()
        data = [[5,8,9,1,7],
                [7,8,0,2,3]]

        self.model = TableModel(data)
        self.table.setModel(self.model)
        self.setCentralWidget(self.table)

runMain(TableView)