# Create a class named Cat for which calling Cat.generic_greeting prints Hello! I'm a cat!.

class Cat:
    @classmethod
    def generic_greeting(cls):
        print('Hi, Im a cat!')

kitty = Cat()
kitty.generic_greeting()      # Hello! I'm a cat!'

type(kitty).generic_greeting()