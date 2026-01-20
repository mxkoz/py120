class SmartLamp:
    def __init__(self, color, number):
        self.color = color
        self.brightness = number

    def glow(self):
        return (f'The lamp glows {self.color} with brightness {self.brightness}.')

    @property
    def color(self):                    # Getter for _color
        return self._color

    @color.setter
    def color(self, color):             # Setter for _color
        if not isinstance(color, str):
            raise TypeError('Color must be a color name.')

        self._color = color

    @property
    def brightness(self):
        return self._brightness
    
    @brightness.setter
    def brightness(self, number):
        if not isinstance(number, int):
            raise TypeError('Must be a number')
        if number > 100 or number < 0:
            raise ValueError('Must be between 0 and 100')

        self._brightness = number


# Your task for this problem is to add a brightness property to this class. Your code should work as shown in the following test code:

lamp = SmartLamp('blue', 70)
print(lamp.color)      # blue
print(lamp.brightness)
print(lamp.glow())     # The lamp glows blue with brightness 70%.

lamp.color = 'red'
lamp.brightness = 90
print(lamp.color)      # red
print(lamp.brightness) # 90
print(lamp.glow())     # The lamp glows red with brightness 90%.

lamp.brightness = 120
# ValueError: Brightness must be between 0 and 100.