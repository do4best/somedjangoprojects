import sys
from PySide6.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout, QLabel, QPushButton
)


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()

        # 1. Inherited QWidget capabilities (window title & size)
        self.setWindowTitle("QMainWindow vs QWidget Demo")
        self.resize(400, 300)

        # 2. QMainWindow-ONLY capabilities (Menu Bar & Status Bar)
        menu = self.menuBar().addMenu("File")
        menu.addAction("Exit", self.close)

        self.statusBar().showMessage("Ready (Status bar from QMainWindow)")

        # 3. Standard QWidget acting as the container for main content
        central_widget = QWidget()
        layout = QVBoxLayout(central_widget)  # Layouts attach to QWidget, not QMainWindow

        label = QLabel("I am inside a standard QWidget!")
        button = QPushButton("Click Me")
        button.clicked.connect(lambda: self.statusBar().showMessage("Button clicked!"))

        layout.addWidget(label)
        layout.addWidget(button)

        # 4. Place the QWidget into the QMainWindow's central slot
        self.setCentralWidget(central_widget)


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()  # Inherited from QWidget
    sys.exit(app.exec())
