# pyqt6_investigation.py

import sys

from PyQt6.QtWidgets import QApplication, QMessageBox, QWidget, QPushButton, QListWidget, QListWidgetItem

from userdao import UserDao

app = QApplication(sys.argv)
window = QWidget()
window.setWindowTitle("PyQt6 Investigation")
window.setGeometry(1200, 200, 600, 400)

def on_btn_clicked():
    QMessageBox.information(window, "You Clicked", "Button was clicked")

btn = QPushButton("Press Me", window)
btn.clicked.connect(on_btn_clicked)

user_list = QListWidget(window)
user_list.move(10, 50)

# read the users from the database
dao = UserDao()
users = dao.get_users()

# add the users to the listbox
for user in users:
    user_list.addItem(QListWidgetItem(user.name))

window.show()
app.exec()
