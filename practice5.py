class login :
    def __init__(self, username, email, password):
        self.username = username
        self.email = email
        self.password = password

    def print_details(self):
        return f"Username: {self.username}, Email: {self.email}"
obj = login("Anmol","nigamjiji@gmail.com" , "12345")
obj.print_details()
print(obj.print_details())