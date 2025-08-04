class login:
    def __init__(self):
        self._name = " "
    def setter(self, name):
        self._name = name
    def getter(self):
        return f"{self._name}"    
obj = login()
obj.setter("Anmol")
print(obj.getter())  # This will raise an AttributeError since 'name' is not