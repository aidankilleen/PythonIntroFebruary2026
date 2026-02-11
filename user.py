# user.py

class User:
    # when an object is created the __init__ method is called
    def __init__(self, id, name, email, active):
        # add properties to the object in the constructor
        self.id = id
        self.name = name
        self.email = email
        self.active = active
    
    def __str__(self):
        return f"{self.id}:{self.name} {self.email} {"Active" if self.active else "Inactive"}"
    
    def __repr__(self):
        return str(self) #f"{self.id}:{self.name} {self.email} {"Active" if self.active else "Inactive"}"
    
    def display(self):
        print ("User:")
        print (f"{self.id}:{self.name} {self.email} {"Active" if self.active else "Inactive"}")
        pass

if __name__ == "__main__":
    user = User(1, "Alice", "alice@gmail.com", True)
    print (user.name)
    user.display()
    print(user)

