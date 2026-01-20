# #Create a Car class that meets these requirements:

# Each Car object should have a model, model year, and color provided at instantiation time.
# You should have an instance variable that keeps track of the current speed. Initialize it to 0 when you instantiate a new car.
# Create instance methods that let you turn the engine on, accelerate, brake, and turn the engine off. Each method should display an appropriate message.
# Create a method that prints a message about the car's current speed.
# Write some code to test the methods.

class Car:
    def __init__(self, model, model_year, color):
        self.current_speed = 0
        self._model = model
        self._model_year = model_year
        self.color = color

    @property
    def model(self):
        return self._model
    
    @property
    def model_year(self):
        return self._model_year

    @property
    def color(self):
        return self._color
    
    def spray_paint(self, spray_color):
        print(f'Your car was {self._color} but it will be painted {spray_color}')
        self._color = spray_color
        return (f'Your car is now {self._color}')
    
    @color.setter
    def color (self, new_color):
        self._color = new_color
    
    def engine_on(self):
        self.engine = 'on'
        return ('Engine is on')

    def engine_off(self):
        self.engine = 'off'
        return ('Engine is off')
    
    def accelerate(self, number):
        self.current_speed += number
        return (f'You accelerated {number}; current speed is {self.current_speed}')
    
    def brake(self, number):
        self.current_speed -= number
        return (f'You decelerated {number}; current speed is {self.current_speed}')
    
    @staticmethod
    def calculate_mpg(
        miles, gallons):
        mileage = (miles / gallons)
        return (f'{mileage} miles per gallon')

C_max = Car('Ford', '2016', 'White')
print(C_max.engine_on())
print(C_max.accelerate(20))
print(C_max.accelerate(100))
print(C_max.brake(120))
print(C_max.engine_off())
print(C_max.color)
C_max.color = 'Pink'
print(C_max.color)
print(C_max.model)
print(C_max.model_year)
print(C_max.spray_paint('yellow'))
print(Car.calculate_mpg(100, 10))


class Person:
    def __init__(self, first, last):
        self.first = first
        self.last = last
    @property
    def first(self):
        return self._first
    
    @first.setter
    def first(self, new_name):
        if not new_name.isalpha():
            raise TypeError('Names must be all alphabetical characters')
        self._first = new_name

    @property
    def last(self):
        return self._last

    @last.setter
    def last(self, last):
        if not last.isalpha():
            raise TypeError('Names must be all alphabetical')
        self._last = last

    @property
    def full_name(self):
        return (f'{self._first.title()} {self._last.title()}')

Max = Person('max', 'kkozlowski')
print(Max.first)
print(Max.last)
Max.last = 'Shmozlowski'
print(Max.last)
print(Max.full_name)



#Using decorators, add getter and setter methods to your Car class so you can view and change the color of your car. You should also add getter methods that let you view but not modify the car's model and year. Don't forget to write some tests.

print()