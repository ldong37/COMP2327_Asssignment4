"""Defines the ClientServicesWindow class."""

__author__ = "Dong Le Quoc Bao"
__version__ = "1.0.0"
# pylint: disable=no-member

from decimal import Decimal


from PySide6.QtCore import Qt, Slot
from PySide6.QtWidgets import QTableWidgetItem

from account.account_status import AccountStatus
from account.bank_account import BankAccount
from account.client import Client

from ui.about_dialog import AboutDialog
from ui.base.main_window import MainWindow
from ui.client_transaction_dialog import ClientTransactionDialog


class ClientServicesWindow(MainWindow):
    """Represents the main window of the client services application"""
    
    def __init__(self) -> None:
        """Initializes a new instance of the Client ServicesWindow class"""
       
        super().__init__()
       
        self.setWindowTitle("Yarrow-Mullein Bank :: Client Services")

        self.__clients = self.__load_client_data()
        self.__accounts = {}

        self.__reset_display()

        self._client_number_line_edit.textChanged.connect(
           self.__client_number_changed)
        self._search_button.clicked.connect(self.__search_button_clicked)
        self._account_table.cellDoubleClicked.connect(
           self.__account_row_double_clicked)
        self._exit_action.triggered.connect(self.__exit_action_triggered)
        self._clear_action.triggered.connect(self.__clear_action_triggered)
        self._about_action.triggered.connect(self.__about_action_triggered)
        
    
    def __load_client_data(self) -> list:
       """Returns a list containing all clients and their accounts.
          Returns:
            list: A list of clients. Each client is a list structured as
                [client id, first name, last name, email, [accounts]].
                Each account is a list structured as
                [account id, client id, balance, status].
       """
        
         # Status digits: 0 = INACTIVE, 1 = ACTIVE, 2 = SUSPENDED, 3 = CLOSED
       return [
            ["1001", "Pixell", "River", "pixell.river@ymbank.ca",
             [["11111111", "1001", "1000.00", "1"],
              ["11111112", "1001", "250.75", "2"]]],
            ["1002", "Bruce", "Wayne", "bruce.wayne@ymbank.ca",
             [["22222222", "1002", "5000.00", "1"]]],
            ["1003", "Clark", "Kent", "clark.kent@ymbank.ca",
             [["33333333", "1003", "75.10", "1"],
              ["33333334", "1003", "0.00", "0"],
              ["33333335", "1003", "12.00", "3"]]],
            ["1004", "Diana", "Prince", "diana.prince@ymbank.ca",
             [["44444444", "1004", "1500.50", "1"]]],
        ]
       
    def __reset_display(self) -> None:
        """Sets the widgets to their initial state, except the text of
        the client number line edit."""

        self._name_label.clear()
        self._email_label.clear()
        self._search_error_label.clear()
        self._search_error_label.setVisible(False)
        self._search_button.setEnabled(True)
        self._account_table.setRowCount(0)
        self._client_number_line_edit.setFocus()
        
        
    def __find_client(self, client_number: str) -> list | None:
        """Finds a client by client number.

        Args:
            client_number (str): The client number to search for.

        Returns:
            list | None: The client data, or None if not found.
        """

        for client in self.__clients:
            if client[0] == client_number:
                return client

        return None
     
    def __get_account(self, account_number: str) -> BankAccount:
        """Returns the BankAccount for the account number. The account
        is created the first time it is requested so that changes to
        its balance persist between searches.

        Args:
            account_number (str): The account number.

        Returns:
            BankAccount: The bank account.
        """

        if account_number not in self.__accounts:
            for client_data in self.__clients:
                for account_data in client_data[4]:
                    if account_data[0] == account_number:
                        owner = Client(int(client_data[0]),
                                       f"{client_data[1]} {client_data[2]}",
                                       client_data[3])
                        self.__accounts[account_number] = BankAccount(
                            int(account_data[0]),
                            Decimal(account_data[2]),
                            owner,
                            AccountStatus(int(account_data[3])))

        return self.__accounts[account_number]
    
    def __current_balance(self, account_data: list) -> Decimal:
        """Returns the latest balance of an account.

        Args:
            account_data (list): The account data.

        Returns:
            Decimal: The balance.
        """

        if account_data[0] in self.__accounts:
            return self.__accounts[account_data[0]].balance

        return Decimal(account_data[2])
     
    def __populate_account_table(self, accounts: list) -> None:
        """Adds a row to the accounts table for each account.

        Args:
            accounts (list): The account data of the client.
        """

        self._account_table.setRowCount(0)

        for account_data in accounts:
            row = self._account_table.rowCount()
            self._account_table.insertRow(row)

            number_item = QTableWidgetItem(account_data[0])
            number_item.setTextAlignment(
                Qt.AlignmentFlag.AlignLeft | Qt.AlignmentFlag.AlignVCenter)

            balance_item = QTableWidgetItem(
                f"${self.__current_balance(account_data):,.2f}")
            balance_item.setTextAlignment(
                Qt.AlignmentFlag.AlignRight | Qt.AlignmentFlag.AlignVCenter)

            status = AccountStatus(int(account_data[3])).name
            status_item = QTableWidgetItem(status)
            status_item.setTextAlignment(Qt.AlignmentFlag.AlignCenter)

            self._account_table.setItem(row, 0, number_item)
            self._account_table.setItem(row, 1, balance_item)
            self._account_table.setItem(row, 2, status_item)
            
    @Slot()
    def __client_number_changed(self) -> None:
        """Resets the display when the client number text changes."""

        self.__reset_display()

    @Slot()
    def __search_button_clicked(self) -> None:
        """Looks up the client and displays their details."""

        self._client_number_line_edit.setFocus()
        self._client_number_line_edit.selectAll()

        client = self.__find_client(self._client_number_line_edit.text().strip())

        if client is None:
            self._search_error_label.setText("Client not found")
            self._search_error_label.setVisible(True)
            return

        self._search_error_label.setVisible(False)
        self._search_button.setEnabled(False)
        self._name_label.setText(f"{client[1]} {client[2]}")
        self._email_label.setText(client[3])
        self.__populate_account_table(client[4])
        
    @Slot(int, int)
    def __account_row_double_clicked(self, row: int, column: int) -> None:
        """Shows the transaction dialog for an active account.

        Args:
            row (int): The row that was double clicked.
            column (int): The column that was double clicked.
        """

        status = self._account_table.item(row, 2).text()

        if status != AccountStatus.ACTIVE.name:
            return

        account = self.__get_account(self._account_table.item(row, 0).text())
        dialog = ClientTransactionDialog(account)

        if int(dialog.exec()) == 0:
            self._account_table.item(row, 1).setText(f"${account.balance:,.2f}")
    
    
    @Slot()
    def __exit_action_triggered(self) -> None:
        """Closes the window."""

        self.close()
        
    @Slot()
    def __clear_action_triggered(self) -> None:
        """Resets the window back to its initial state."""

        self._client_number_line_edit.clear()
        self.__reset_display()
        
    @Slot()
    def __about_action_triggered(self) -> None:
        """Shows the about dialog."""

        AboutDialog().exec()