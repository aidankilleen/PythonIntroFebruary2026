# main.py
from PyQt6.QtWidgets import (
    QApplication, QWidget, QVBoxLayout, QListWidget,
    QListWidgetItem, QPushButton
)
from userdao import UserDao
from usereditdialog import UserEditDialog


class MainWindow(QWidget):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("User Manager")

        layout = QVBoxLayout()

        # --- Add User button ---
        self.btn_add = QPushButton("Add User")
        layout.addWidget(self.btn_add)

        # --- List box ---
        self.lst_users = QListWidget()
        layout.addWidget(self.lst_users)

        self.setLayout(layout)

        # DAO
        self.dao = UserDao()

        # Load initial data
        self.load_users()

        # Connect signals
        self.lst_users.itemDoubleClicked.connect(self.edit_user)
        self.btn_add.clicked.connect(self.add_user)

    def load_users(self):
        """Reload the list of users from the database."""
        self.lst_users.clear()
        users = self.dao.get_users()

        for user in users:
            item = QListWidgetItem(f"{user.id}: {user.name} ({user.email})")
            item.setData(1000, user)   # store User object
            self.lst_users.addItem(item)

    def edit_user(self, item):
        """Open dialog to edit an existing user."""
        user = item.data(1000)

        dlg = UserEditDialog(user, self)
        if dlg.exec():  # Save clicked
            updated_user = dlg.get_user()
            self.dao.update(updated_user)
            self.load_users()

    def add_user(self):
        """Open dialog to add a new user."""
        dlg = UserEditDialog(None, self)
        if dlg.exec():  # Save clicked
            new_user = dlg.get_user()
            added_user = self.dao.add(new_user)
            self.load_users()


# --- Application entry point ---
if __name__ == "__main__":
    app = QApplication([])
    window = MainWindow()
    window.show()
    app.exec()