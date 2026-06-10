# # Write a program that asks the user for two numbers and divides the first number by the second number. Handle any potential ZeroDivisionError or ValueError exceptions (there is no need to retry inputs in this problem).

# try:
#     num1 = float(input('Enter the first number: '))
#     num2 = float(input('Enter the second number: '))
#     result = num1 / num2
# except ZeroDivisionError:
#     print('Cannot divide by zero!')
# except ValueError:
#     print('Please enter valid numbers!')
# else:
#     print(f'The result is: {result}')
# finally:
#     print('End of program')


# Write a program that asks the user for a number. If the input isn't a number, let Python raise an appropriate exception. If the number is negative, raise a ValueError with an appropriate error message. If the number isn't negative, print a message that shows its value.

class NegativeNumberError(ValueError):
    print ("Negative numbers are not allowed")

num = float(input('Enter a number: '))
if num < 0:
    raise NegativeNumberError('Negative numbers are not allowed!')
print(f'You entered {num}')
