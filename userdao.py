# userdao.py
import sqlite3
from user import User

class UserDao:
    def __init__(self):
        self.filename = "C:\\work\\training\\databases\\userdb.db"
        self.conn = sqlite3.connect(self.filename)
    
    def get_users(self):
        users = []
        sql = "SELECT * FROM users"
        cursor = self.conn.execute(sql)

        for record in cursor:
            id, name, email, active = record
            user = User(id, name, email, active)
            users.append(user)

        return users
    
    def add(self, user):
        sql = f"""
            INSERT INTO users
            (name, email, active)
            VALUES(?, ?, ?)
            """
        print(sql)
        cursor = self.conn.execute(sql, 
                                   (user.name, 
                                    user.email, 
                                    user.active))
        self.conn.commit()
        newid = cursor.lastrowid
        return User(newid, user.name, user.email, user.active)
    
    def delete(self, id):
        sql = f"DELETE FROM users WHERE id = ?"
        self.conn.execute(sql, (id,))
        self.conn.commit()
    
    def update(self, user):
        sql = f"""
        UPDATE users 
        SET name=?, 
        email=?, 
        active=? 
        WHERE id=?"""
        self.conn.execute(sql, 
                          (user.name, 
                           user.email, 
                           user.active, 
                           user.id))
        self.conn.commit()
    
    def close(self):
        self.conn.close()
        
    def get_user(self, id):
        raise NotImplementedError("TBD")

if __name__ == "__main__":
    dao = UserDao()
    users = dao.get_users()
    for user in users:
        print (user)
