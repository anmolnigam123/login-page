class Parent1:
    def __init__(self):
        pass

    def car(self):
        print('Mercedes')

class Parent2:
    def __init__(self):
        pass

    def home(self):
        print("Villa")

class Child(Parent1, Parent2):
    def __init__(self):
        Parent1.__init__(self)
        Parent2.__init__(self)

obj = Child()
obj.car()   
obj.home()     