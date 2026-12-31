# Import QSqlTableModel to connect our SQLite table to QTableView.
from PyQt6.QtSql import QSqlTableModel


# Create a model for our invoices database table.
def create_invoice_model(parent=None):

    # Create the model.
    model = QSqlTableModel(parent)

    # Tell the model which SQLite table to use.
    model.setTable("invoices")

    # Retrieve records from the invoices table.
    model.select()

    # Return the model so our interface can use it.
    return model