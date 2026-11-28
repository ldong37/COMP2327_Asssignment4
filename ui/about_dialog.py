"""Defines the AboutDialog class."""

__author__ = "Dong Le Quoc Bao"
__version__ = "1.0.0"

from PySide6.QtCore import Qt
from PySide6.QtWidgets import (QDialog,
                               QDialogButtonBox,
                               QLabel,
                               QVBoxLayout)

class AboutDialog(QDialog):
    """Represents a dialog window displaying information about the application"""
    
    def __init__(self) -> None:
        """Initialize a new instance of the AboutDialog class"""
        super().__init__()
        
        self.setWindowTitle("About Yarrow-Mullein Bank")
        self.setModal(True)
        self.setFixedSize(380, 200)

        layout = QVBoxLayout(self)
        layout.setSpacing(10)

        title_label = QLabel("Yarrow-Mullein Bank :: Client Services")
        title_label.setStyleSheet("font-size: 16px; font-weight: bold")
        title_label.setAlignment(Qt.AlignmentFlag.AlignCenter)

        version_label = QLabel("Version 1.0.0")
        version_label.setAlignment(Qt.AlignmentFlag.AlignCenter)

        author_label = QLabel("Developed by YOUR NAME\n"
                              "YOUR_EMAIL@academic.rrc.ca")
        author_label.setAlignment(Qt.AlignmentFlag.AlignCenter)

        button_box = QDialogButtonBox(QDialogButtonBox.StandardButton.Ok)
        button_box.accepted.connect(self.accept) # pylint: disable=no-member

        layout.addWidget(title_label)
        layout.addWidget(version_label)
        layout.addWidget(author_label)
        layout.addStretch()
        layout.addWidget(button_box)