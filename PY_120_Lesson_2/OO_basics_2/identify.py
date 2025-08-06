class Cat:
    number_of_cats = 0
    
    def __init__(self, name):
        self._name = name
        Cat.number_of_cats += 1

    @classmethod
    def total(cls):
        print(cls.number_of_cats)

    @property
    def name(self):
        return self._name
    
    def personal_greeting(self):
        print(f'Hello, my name is {self._name}')

kitty = Cat('Sophie')
kitty.personal_greeting()     # Hello! My name is Sophie!
Cat.total()