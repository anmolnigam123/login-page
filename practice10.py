from abc import ABC, abstractmethod
class AbstractMovement(ABC):
    @abstractmethod
    def move(self):
        pass
class FrontWheelDrive(AbstractMovement):
    def move(self):
        return "Front Wheel Drive moving"
class RearWheelDrive(AbstractMovement):
    def move(self):
        return "Rear Wheel Drive moving"
class AllWheelDrive(AbstractMovement):
    def move(self):
        return "All Wheel Drive moving"
class Vehicle:
    def __init__(self, movement: AbstractMovement):
        self.movement = movement

    def move(self):
        return self.movement.move()
movement = AllWheelDrive()
vehicle = Vehicle(movement)
print(vehicle.move())  # Output: All Wheel Drive moving
movement = FrontWheelDrive()