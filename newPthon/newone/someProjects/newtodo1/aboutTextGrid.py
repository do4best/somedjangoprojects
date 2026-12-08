import numpy as np
from PyQt6.QtCore import QAbstractTableModel, Qt, QModelIndex
from PyQt6.QtWidgets import QTableView

from MyMain import MyMain,mymainrun

class TableModel(QAbstractTableModel):
    def __init__(self,data):
        super(TableModel,self).__init__()
        self._data = data

    def data(self, index, role=Qt.ItemDataRole.DisplayRole):
        if role == Qt.ItemDataRole.DisplayRole:
            return self._data[index.row()][index.column()]
        return None

    def rowCount(self,parent=QModelIndex()):
        return self._data.shape[0]
    def columnCount(self,parent=QModelIndex()):
        return self._data.shape[1]


class MainData(MyMain):
    def __init__(self):
        super().__init__()
        self.tableModel = QTableView(self)

        data = np.array(
            [
                [1,0,9],
                [1, 0, -1],
                [3,5,2],
                [3, 5, -1],
                [5, 0, 9],
            ]
        )
        self.model = TableModel(data)
        self.tableModel.setModel(self.model)
        self.setCentralWidget(self.tableModel)
        self.setGeometry(600,100,400,200)

mymainrun(MainData)

