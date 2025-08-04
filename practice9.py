class Bird:
    def fly(self):
        return"Bird can fly"
class Fish:
    def swim(self):
        return"Fish can swim"
    
def move(animal):
    return animal.fly() if hasattr(animal, 'fly') else animal.swim()

bird = Bird()
fish = Fish()

print(move(bird))  # Output: Bird can fly
print(move(fish))  # Output: Fish can swim