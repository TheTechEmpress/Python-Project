num1 = int( input('Enter your first number: '))
operator = input('Enter an operator [+, -, *, /]')
num2 = int(input('Enter your second number: '))


if operator == '+':
    print(f"Result is {num1 + num2}")
elif operator == '-':
    print(f"Result is {num1 - num2}")
elif operator == '*':
    print(f"Result is {num1 * num2}")
elif operator == "/":
    
    print(f"Result is {num1 / num2}")
else:
    ('Invalid Operator.')

