"""Defines the ClientTransactionDialog class."""

__author__ = "Dong Le Quoc Bao"
__version__ = "1.0.0"
# pylint: disable=no-member

from decimal import Decimal, InvalidOperation

from PySide6.QtCore import Slot
from PySide6.QtWidgets import QMessageBox

from account.bank_account import BankAccount

from ui.base.transaction_dialog import TransactionDialog

class ClientTransactionDialog(TransactionDialog):
    """Represents a dialog for depositing to or withdrawing from a BankAccount"""
    
    def __init__(self, account: BankAccount) -> None:
        """Initializes a new instance of the ClientTransactionDialog class.

        Args:
            account (BankAccount): The account being processed.
        """

        super().__init__()

        self.__account = account

        self.setWindowTitle("Yarrow-Mullein Bank :: Account Transaction")

        self._account_number_label.setText(str(account.account_id))
        self._current_balance_label.setText(f"${account.balance:,.2f}")
        self._transaction_type_combobox.setCurrentIndex(-1)
        self._transaction_type_combobox.setFocus()
        self._amount_line_edit.clear()
        self._transaction_error_label.clear()

        self._process_transaction_button.clicked.connect(
            self.__process_button_clicked)
    
    @Slot()
    def __process_button_clicked(self) -> None:
        """Validates the input, confirms and processes the transaction."""

        transaction_type = self._transaction_type_combobox.currentText()

        if self._transaction_type_combobox.currentIndex() == -1:
            self._transaction_error_label.setText(
                "Please choose a transaction type.")
            return

        try:
            amount = Decimal(self._amount_line_edit.text().strip())
        except InvalidOperation:
            amount = None

        if (amount is None
                or not amount.is_finite()
                or amount <= 0
                or amount.as_tuple().exponent < -2):
            self._transaction_error_label.setText(
                "Please enter a valid amount.")
            return

        self._transaction_error_label.clear()
        
        
        message_box = QMessageBox(self)
        message_box.setWindowTitle("Process Transaction")
        message_box.setIcon(QMessageBox.Icon.Question)
        message_box.setText(f"{transaction_type} ${amount:,.2f}\n"
                            "Complete this transaction?")
        message_box.setStandardButtons(QMessageBox.StandardButton.Yes
                                       | QMessageBox.StandardButton.No
                                       | QMessageBox.StandardButton.Cancel)
        message_box.setDefaultButton(QMessageBox.StandardButton.Cancel)

        choice = message_box.exec()

        if choice == QMessageBox.StandardButton.No:
            self.done(0)
        elif choice == QMessageBox.StandardButton.Yes:
            self.__process_transaction(transaction_type, amount)
        
        
    def __process_transaction(self, transaction_type: str, amount: Decimal) -> None:
        """Applies the transaction to the account and closes the dialog.

        Args:
            transaction_type (str): Either Deposit or Withdraw.
            amount (Decimal): The amount of the transaction.
        """

        try:
            if transaction_type == "Deposit":
                self.__account.deposit(amount)
            else:
                self.__account.withdraw(amount)
        except Exception:
            QMessageBox.critical(self,
                                 "Transaction Error!",
                                 "An error occurred while processing the "
                                 "transaction.")
            self.done(1)
            return

        self.done(0)