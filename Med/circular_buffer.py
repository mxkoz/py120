class CircularBuffer:
    def __init__(self, list_length):
        self.buffer = [None] * list_length
        self.list_length = list_length
        self.next_oldest = None
        self.oldest = None

    def put(self, digit):
        None_count = 
        for item in self.buffer:
            None_count
        
        # if None in self.buffer:
        #     if self.buffer[0] == None:
        #         self.buffer[0] == digit
        #         self.o
        #         return None
        #     if self.buffer[1] == None:
        #         self.buffer[1] == digit
        #         return None
        #     if self.buffer[2] == None:
        #         self.buffer[2] == digit
        #         return None
        else:
            self.get()
            self.buffer.append(digit)
    
    def get(self):
        self.buffer.pop(0)
    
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