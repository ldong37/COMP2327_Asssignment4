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