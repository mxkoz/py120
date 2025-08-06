class Cat:
    def speak(self):
        return 'bark!'

    def sleep(self):
        return 'sleeping!'

    def run(self):
        return 'running!'

    def jump(self):
        return 'jumping!'

class Dog(Cat):
      def fetch(self):
        return 'fetching!'

class Bulldog(Dog):
    def sleep(self):
        return 'snoring'

teddy = Dog()
print(teddy.speak())      # bark!
print(teddy.sleep())       # sleeping!

karl = Bulldog()
print(karl.speak())       # bark!
print(karl.sleep())        # snoring!
