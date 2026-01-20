class Animal:
    def __init__(self, name, age, legs, species, status):
        self.name = name
        self.age = age
        self.legs = legs
        self.species = species
        self.status = status

    def introduce(self):
        return (f"Hello, my name is {self.name} and I am "
                f"{self.age} years old and {self.status}.")
    

class Cat(Animal):
    def __init__(self, name, age, status):
        self.name = name
        self.age = age
        self.status = status
        self.species = 'cat'
        self.legs = 4

    def introduce(self):
        return f'Hello my name is {self.name} and I am {self.age} years old and happyy. Meow meow!'
    
class Dog(Animal):
    def __init__(self, name, age, status):
        self.name = name
        self.age = age
        self.status = status
        self.species = 'Dog'
        self.legs = 4

    def introduce(self):
        return f'super.Hello my name is {self.name} and I am {self.age} years old and happyy. Woof woof!'
    def greet_owner(self):
        return f'hi daddy! woof woof'

cat = Cat("pepe", 4, "happy")
print(cat.introduce())