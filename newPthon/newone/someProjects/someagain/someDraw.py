from PyQt6.QtCore import Qt
from PyQt6.QtGui import QPixmap, QPainter, QPen, QColor, QBrush, QFont
from PyQt6.QtWidgets import QMainWindow, QLabel, QApplication
import sys
from random import randint,choice

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.label = QLabel(self)
        self.canvas = QPixmap(400,300)
        self.canvas.fill(Qt.GlobalColor.white)
        self.label.setPixmap(self.canvas)
        self.setCentralWidget(self.label)
        self.draw_something()

    def draw_something(self):
        colors = [
            "#FFD141",
            "#376F9F",
            "#0D1F2D",
            "#E9EBEF",
            "#EB5160"
        ]
        painter = QPainter(self.canvas)
        pen = QPen()
        pen.setWidth(3)
        font = QFont()
        font.setFamily("Times New Roman")
        font.setBold(True)
        font.setPointSize(40)
        painter.setFont(font)
        pen.setColor(QColor(choice(colors)))
        painter.setPen(pen)
        brush = QBrush(QColor(choice(colors)))
        brush.setStyle(Qt.BrushStyle.SolidPattern)
        painter.setBrush(brush)
        for n in range(50):
            x = randint(0, self.width()-1)
            y = randint(0, self.height()-1)
            painter.drawText(

                x,
                y,"Hello World"
            )

        painter.end()
        self.label.setPixmap(self.canvas)

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    app.exec()