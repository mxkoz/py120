class CircularBuffer:
    def __init__(self, starting_digit):
        self.list = []
        self.put(starting_digit)
    
    def put(self, digit):
        if len(self.list) < 3:
            self.list.append(digit)
        else:
            self.get()
            self.list.append(digit)
    
    def get(self):
        if len(self.list) > 0:
            self.list.pop(0)
        else:
            return None

    

buffer = CircularBuffer(3)

print(buffer.get() is None)          # True

buffer.put(1)
buffer.put(2)
print(buffer.get())             # True

buffer.put(3)
buffer.put(4)
print(buffer.get())             # True

buffer.put(5)
buffer.put(6)
buffer.put(7)
print(buffer.get() == 5)             # True
print(buffer.get() == 6)             # True
print(buffer.get() == 7)             # True
print(buffer.get() is None)          # True

buffer2 = CircularBuffer(4)

print(buffer2.get() is None)         # True

buffer2.put(1)
buffer2.put(2)
print(buffer2.get() == 1)            # True

buffer2.put(3)
buffer2.put(4)
print(buffer2.get() == 2)            # True

buffer2.put(5)
buffer2.put(6)
buffer2.put(7)
print(buffer2.get() == 4)            # True
print(buffer2.get() == 5)            # True
print(buffer2.get() == 6)            # True
print(buffer2.get() == 7)            # True
print(buffer2.get() is None)         # True