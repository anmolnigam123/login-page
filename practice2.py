class GP:
    def _init_(self):
        pass

    def car(self):
        print('Have 5')
class Parent(GP):
    def __init__(self):
        pass

    def home(self):
        print("Have 2")
class Child(Parent):
    def __init__(self):
        pass

obj =Child()
obj.car()
obj.home()