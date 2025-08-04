class Engine:
    def start(self):
        print('Engine Started')

class Car:
    def __init__(self, obj: Engine):
        self.engine = obj

    def carstart(self):
        self.engine.start()

c = Car(Engine())
c.carstart()