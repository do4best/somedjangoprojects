# Import QSqlDatabase to manage database connections.
from PyQt6.QtSql import QSqlDatabase,QSqlQuery

# Import QSqlQuery to execute SQL commands.



# Establish a connection to our SQLite database.
# We will implement the connection logic later.
def create_connection():
    # Create a database connection using the SQLite driver.
    db = QSqlDatabase.addDatabase("QSQLITE")

    # Specify the database filename.
    # SQLite will create this file if it doesn't already exist.
    db.setDatabaseName("shop.db")

    # Attempt to open the database connection.
    if not db.open():
        print("Database connection failed!")
        return False

    # Connection established successfully.
    print("Database connected successfully!")
    return True

# Create the required database tables if they do not exist.
# We will implement the table structure later.
def create_tables():

    # Create a query object using our open database connection.
    query = QSqlQuery()

    # Execute SQL to create the invoice table.
    success = query.exec("""
        CREATE TABLE IF NOT EXISTS invoices (
            Id INTEGER PRIMARY KEY AUTOINCREMENT,
            Invoice TEXT NOT NULL,
            Item TEXT NOT NULL,
            Make TEXT,
            Rate REAL,
            Type TEXT,
            Total REAL
        )
    """)

    # Check whether the SQL command succeeded.
    if not success:
        print("Failed to create table:", query.lastError().text())
        return False

    print("Invoice table is ready!")
    return True

# Insert a new invoice record into the SQLite database.
def insert_invoice(invoice, item, make, rate, item_type, total):

    # Create a SQL query object.
    query = QSqlQuery()

    # Prepare the SQL INSERT statement.
    # Placeholders protect against SQL injection.
    query.prepare("""
        INSERT INTO invoices
        (invoice, item, make, rate, type, total)
        VALUES (?, ?, ?, ?, ?, ?)
    """)

    # Bind each Python value to its corresponding placeholder.
    query.addBindValue(invoice)
    query.addBindValue(item)
    query.addBindValue(make)
    query.addBindValue(rate)
    query.addBindValue(item_type)
    query.addBindValue(total)

    # Execute the INSERT statement.
    if not query.exec():
        print("Insert failed:", query.lastError().text())
        return False

    # Record inserted successfully.
    print("Invoice saved successfully!")
    return True
def update_invoice(
    record_id: int,
    invoice: str,
    item: str,
    make: str,
    rate: float,
    item_type: str,
    total: float
) -> bool:

    # Create a query object.
    query = QSqlQuery()

    # Prepare the SQL UPDATE statement.
    query.prepare("""
        UPDATE invoices
        SET Invoice = ?,
            Item = ?,
            Make = ?,
            Rate = ?,
            Type = ?,
            Total = ?
        WHERE Id = ?
    """)

    # Bind values in the same order as the placeholders.
    query.addBindValue(invoice)
    query.addBindValue(item)
    query.addBindValue(make)
    query.addBindValue(rate)
    query.addBindValue(item_type)
    query.addBindValue(total)

    # Identify the exact database record to update.
    query.addBindValue(record_id)

    # Execute the SQL statement.
    if not query.exec():
        print("Update failed:", query.lastError().text())
        return False

    print("Invoice updated successfully!")
    return True
def delete_invoice(record_id: int) -> bool:
    # Create a SQL query object.
    query = QSqlQuery()

    # Prepare the DELETE statement.
    # WHERE ensures we target only the selected record.
    query.prepare("""
        DELETE FROM invoices
        WHERE Id = ?
    """)

    # Bind the selected record's unique database ID.
    query.addBindValue(record_id)

    # Execute the DELETE statement.
    if not query.exec():
        print("Delete failed:", query.lastError().text())
        return False

    # Check whether a record was actually deleted.
    if query.numRowsAffected() == 0:
        print("No matching record found.")
        return False

    print("Invoice deleted successfully!")
    return True
