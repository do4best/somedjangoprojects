import sys
# Import the controller that handles our button actions.
from controller import InvoiceController
# Import our invoice table model.
from invoice_model import create_invoice_model
from PyQt6.QtWidgets import QWidget,QApplication

from newshopproject import Ui_Form
# Import our database connection function.
from database import create_connection,create_tables

class MainUi(QWidget):
    def __init__(self):
        super().__init__()
        self.ui = Ui_Form()
        self.ui.setupUi(self)

        # Create the invoice model.
        self.model = create_invoice_model(self)

        # Connect the model to our QTableView.
        self.ui.result_table.setModel(self.model)

        # Create the controller and pass the UI and model.
        self.controller = InvoiceController(self.ui, self.model)

        # Connect the Add button to the controller.
        self.ui.add_btn.clicked.connect(
            self.controller.add_invoice
        )
        # Connect the table click signal to select_invoice().
        self.ui.result_table.clicked.connect(
            self.controller.select_invoice
        )

        # Connect the Clear button to our controller.
        self.ui.clear_btn.clicked.connect(
            self.controller.clear_fields
        )
        # Connect the Update button to the update_record method.
        self.ui.update_btn.clicked.connect(self.controller.update_record)

        # Connect the delete button to the update_record method.
        self.ui.delete_btn.clicked.connect(self.controller.delete_record)

        # Connect the Search button to the controller.
        self.ui.search_btn.clicked.connect(self.controller.search_record)


if __name__ == "__main__":
    # Create the Qt application.
    app = QApplication(sys.argv)

    # Establish the SQLite database connection.
    if not create_connection():
        sys.exit(1)

        # Create the invoices table if it doesn't exist.
    if not create_tables():
        sys.exit(1)

    # Create and display our Shop Invoice window.
    form = MainUi()
    form.show()

    # Start the Qt event loop.
    sys.exit(app.exec())