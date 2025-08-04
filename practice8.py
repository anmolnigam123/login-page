from abc import ABC, abstractmethod

class AbstractEngine(ABC):
    @abstractmethod
    def start(self):
        pass

class DieselEngine(AbstractEngine):
    def start(self):
        print('Diesel Engine Started')

class ElectricEngine(AbstractEngine):
    def start(self):
        print('Electric engine Started')

class Car:
    def __init__(self, engine: AbstractEngine):
        self.engine = engine

    def start(self):
        self.engine.start()
engine = ElectricEngine()
car = Car(engine)
car.start()