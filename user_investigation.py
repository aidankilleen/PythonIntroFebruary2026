# user_investigation.py

from user import User

user = User(2, "Bob", "bob@gmail.com", True)
print (user)

users = [
    User(1, "Alice", "alice@gmail.com", True),
    User(2, "Bob", "bob@gmail.com", True),
    User(3, "Carol", "carol@gmail.com", False),
    User(4, "Dan", "dan@gmail.com", False),
    User(5, "Eve", "eve@gmail.com", True)
]
for user in users:
    print (user)

active_users = [user for user in users if user.active]

print (active_users)


