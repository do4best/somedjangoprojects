# Controller for handling Shop Invoice operations.
# This module will connect the user interface
# with our database operations.
from PyQt6.QtWidgets import QMessageBox
# Import our database insertion function.
from database import insert_invoice

class InvoiceController:

    # Initialize the controller.
    def __init__(self, ui, model):

        # Store a reference to our Qt Designer interface.
        self.ui = ui

        # Store a reference to our SQLite table model.
        self.model = model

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
        success = insert_invoice(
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

    # Select an existing invoice record.
    def select_invoice(self):
        pass

    # Update an existing invoice record.
    def update_invoice(self):
        pass

    # Search for invoice records.
    def search_invoice(self):
        pass

    # Clear the input fields.
    def clear_fields(self):
        pass

    # Delete an invoice record.
    def delete_invoice(self):
        pass