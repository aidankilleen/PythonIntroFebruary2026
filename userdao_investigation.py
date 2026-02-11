# userdao_investigation.py
from user import User
from userdao import UserDao

dao = UserDao()
users = dao.get_users()
for user in users:
    print (user)

print (f"Count before:{len(users)}")
dao.delete(users[-1].id)    # delete the last user

last_user = users[-1]

new_user = User(-1, 
                "Aidan O'Sullivan", 
                "new.user@gmail.com", 
                True)

added_user = dao.add(new_user)
print (f"Added:{added_user}")

last_user.name = "changed" + last_user.name
dao.update(last_user)

users = dao.get_users()
print (f"Count after:{len(users)}")
for user in users:
    print (user)


dao.close()