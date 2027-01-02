# Controller for handling Shop Invoice operations.
# This module will connect the user interface
# with our database operations.
from PyQt6.QtWidgets import QMessageBox
# Import our database insertion function.
from database import insert_invoice, update_invoice, delete_invoice
from PyQt6.QtCore import QModelIndex
from PyQt6.QtSql import QSqlRecord


class InvoiceController:

    # Initialize the controller.
    def __init__(self, ui, model):

        # Store a reference to our Qt Designer interface.
        self.ui = ui

        # Store a reference to our SQLite table model.
        self.model = model
        # Remember the invoice currently selected for editing.
        self.selected_id: int | None = None

    # Called when the user clicks the Add button.
    def add_invoice(self):
        # Read the text from each input field.
        # strip() removes unnecessary spaces.
        invoice = self.ui.edit_id.text().strip()
        item = self.ui.first_edit.text().strip()
        make = self.ui.last_edit.text().strip()

        rate = self.ui.area_edit.text().strip()
        item_type = self.ui.city_edit.text().strip()
        total = self.ui.email_edit.text().strip()

        # Display the values in the console for testing.
        print("A1:", invoice)
        print("Beaker:", item)
        print("China:", make)
        print("500:", rate)
        print("6:", item_type)
        print("3000:", total)
        # Check that required fields are not empty.
        if not invoice or not item:
            QMessageBox.warning(
                None,
                "Missing Information",
                "Invoice and Item are required."
            )
            return

        # Convert Rate and Total from strings to numbers.
        try:
            rate = float(rate)
            total = float(total)

        except ValueError:
            QMessageBox.warning(
                None,
                "Invalid Numbers",
                "Rate and Total must contain valid numbers."
            )
            return

        # Temporary confirmation for testing.
        print("Validation successful!")
        print("Rate:", rate)
        print("Total:", total)
        # Save the validated invoice information into SQLite.
        success:bool = insert_invoice(
            invoice,
            item,
            make,
            rate,
            item_type,
            total
        )

        # Check whether the database insertion succeeded.
        if success:

            # Reload the model to display the new record.
            self.model.select()

            # Inform the user that the invoice was saved.
            QMessageBox.information(
                None,
                "Success",
                "Invoice saved successfully!"
            )

        else:

            # Inform the user if saving failed.
            QMessageBox.warning(
                None,
                "Database Error",
                "Unable to save the invoice."
            )

    def select_invoice(self, index: QModelIndex) -> None:

        # Get the row number of the clicked cell.
        row: int = index.row()

        # Retrieve the database record.
        record: QSqlRecord = self.model.record(row)

        # Store the unique database ID.
        self.selected_id = int(record.value("Id"))

        # Display the selected values in our input fields.
        self.ui.edit_id.setText(str(record.value("invoice")))
        self.ui.first_edit.setText(str(record.value("item")))
        self.ui.last_edit.setText(str(record.value("make")or ""))
        # Remember which invoice the user selected.
        self.selected_id = int(record.value("id"))

        self.ui.area_edit.setText(str(record.value("rate")))
        self.ui.city_edit.setText(str(record.value("type") or ""))
        self.ui.email_edit.setText(str(record.value("total")))
        print("Selected Row:", row)
        print("Invoice:", record.value("invoice"))
        print("Item:", record.value("item"))

    # Update an existing invoice record.
    def update_record(self) -> None:

        # Check whether a record has been selected.
        if self.selected_id is None:
            print("Please select a record first.")
            return

        # Read values from the form.
        invoice = self.ui.edit_id.text()
        item = self.ui.first_edit.text()
        make = self.ui.last_edit.text()

        # Read numeric values.
        try:
            rate = float(self.ui.area_edit.text())
            item_type = self.ui.city_edit.text()
            total = float(self.ui.email_edit.text())

        except ValueError:
            print("Please enter valid numeric values.")
            return

        # Update the selected database record.
        success = update_invoice(
            self.selected_id,
            invoice,
            item,
            make,
            rate,
            item_type,
            total
        )

        # Refresh the table after a successful update.
        if success:
            self.model.select()
            print("Record updated successfully!")

    # Clear the input fields.
    def clear_fields(self) -> None:
        # Clear all six input fields.
        self.ui.edit_id.clear()
        self.ui.first_edit.clear()
        self.ui.last_edit.clear()

        self.ui.area_edit.clear()
        self.ui.city_edit.clear()
        self.ui.email_edit.clear()

    def delete_record(self) -> None:

        # Check whether a record is selected.
        if self.selected_id is None:
            QMessageBox.warning(
                None,
                "Selection Required",
                "Please select an invoice before deleting."
            )
            return

        # Ask the user to confirm deletion.
        reply = QMessageBox.question(
            None,
            "Delete Confirmation",
            "Are you sure you want to delete this invoice?",
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No,
            QMessageBox.StandardButton.No
        )

        # Stop if the user chooses No.
        if reply != QMessageBox.StandardButton.Yes:
            return

        # Delete the selected database record.
        success = delete_invoice(self.selected_id)

        if success:
            # Refresh the table.
            self.model.select()

            # Clear the selected record ID.
            self.selected_id = None

            QMessageBox.information(
                None,
                "Success",
                "Invoice deleted successfully!"
            )

    def search_record(self) -> None:

        # Read the invoice number from the input field.
        invoice = self.ui.edit_id.text().strip()

        # Check whether the user entered an invoice number.
        if not invoice:
            QMessageBox.warning(
                None,
                "Search",
                "Please enter an invoice number."
            )
            return

        # Escape single quotes for the SQL filter.
        safe_invoice = invoice.replace("'", "''")

        # Filter records by invoice number.
        self.model.setFilter(f"Invoice = '{safe_invoice}'")

        # Reload the table using the filter.
        self.model.select()

        # Check whether matching records were found.
        if self.model.rowCount() == 0:
            QMessageBox.information(
                None,
                "Search Result",
                "No matching invoice found."
            )
