# usereditdialog.py
from PyQt6.QtWidgets import (
    QDialog, QVBoxLayout, QHBoxLayout, QLabel,
    QLineEdit, QCheckBox, QPushButton
)
from user import User

class UserEditDialog(QDialog):
    def __init__(self, user=None, parent=None):
        super().__init__(parent)

        self.user = user  # None means "add mode"
        self.setWindowTitle("Edit User" if user else "Add User")

        layout = QVBoxLayout()

        # --- ID (read-only, hidden in add mode) ---
        id_layout = QHBoxLayout()
        id_layout.addWidget(QLabel("ID:"))
        self.txt_id = QLineEdit()
        self.txt_id.setReadOnly(True)
        id_layout.addWidget(self.txt_id)
        layout.addLayout(id_layout)

        # Hide ID field if adding
        if user is None:
            self.txt_id.hide()
            id_layout.itemAt(0).widget().hide()  # hide label too

        # --- Name ---
        name_layout = QHBoxLayout()
        name_layout.addWidget(QLabel("Name:"))
        self.txt_name = QLineEdit()
        name_layout.addWidget(self.txt_name)
        layout.addLayout(name_layout)

        # --- Email ---
        email_layout = QHBoxLayout()
        email_layout.addWidget(QLabel("Email:"))
        self.txt_email = QLineEdit()
        email_layout.addWidget(self.txt_email)
        layout.addLayout(email_layout)

        # --- Active checkbox ---
        self.chk_active = QCheckBox("Active")
        layout.addWidget(self.chk_active)

        # --- Buttons ---
        btn_layout = QHBoxLayout()
        self.btn_save = QPushButton("Save")
        self.btn_cancel = QPushButton("Cancel")
        btn_layout.addWidget(self.btn_save)
        btn_layout.addWidget(self.btn_cancel)
        layout.addLayout(btn_layout)

        self.setLayout(layout)

        # Connect buttons
        self.btn_save.clicked.connect(self.accept)
        self.btn_cancel.clicked.connect(self.reject)

        # Populate fields if editing
        if user:
            self.txt_id.setText(str(user.id))
            self.txt_name.setText(user.name)
            self.txt_email.setText(user.email)
            self.chk_active.setChecked(bool(user.active))

    def get_user(self):
        """Return a User object with updated or new values."""
        name = self.txt_name.text()
        email = self.txt_email.text()
        active = 1 if self.chk_active.isChecked() else 0

        if self.user is None:
            # Create new user (id assigned by DB)
            return User(None, name, email, active)

        # Update existing user
        self.user.name = name
        self.user.email = email
        self.user.active = active
        return self.user