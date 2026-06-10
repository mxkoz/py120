# Write a function that takes a list of numbers and returns the inverse of each number (if n is a number, then 1 / n is its inverse). Handle any exceptions that might occur.

def number_inverter(number_list):
    new_list = []
    for number in number_list:
        try:
            1 / number
        except ZeroDivisionError:
            new_list.append(float('inf'))
        else:
            new_list.append(1 / number)
    return new_list
        
numbers = [1, 2, 0, 3, 4]

print(number_inverter(numbers))