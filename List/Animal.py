class Animal:
    def __init__(self, name):
        self.name = name

    def speak(self):
        print("Animal sound")

    def eat(self):
        print("Eating food")


class Dog(Animal):
    def speak(self):
        print("barking sound")

    def eat(self):
        print("eating chicken")


dog = Dog("Dog")
dog.speak()
dog.eat()
