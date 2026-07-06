class Animal:
    def __init__(self, name):
        self.name = name
    def speak(self):

        return f"{self.name} makes a sound"
class Dog(Animal):
    def speak(self):
        return f"{self.name} says Woof!"
class Cat(Animal):
    def speak(self):
        return f"{self.name} says Meow!"
if __name__ == "__main__":
    animals = [Dog("Rex"), Cat("Cat"), Animal("Generic Animal")]
    for a in animals:
        print(a.speak())
