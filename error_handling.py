# age = int(input('Enter your age'))
# print(f'You are {age} years old')

# try:
#     # code that must raise error
# except ErrorType:
#     # code to run if error happens


# try:
#     num = int(input('Enter a number: '))
#     print(f'You entered {num}')
# except ValueError:
#     print('Pleae enter a valid number')
 

# try:
#     f = open('notes.txt')
# except FileNotFoundError:
#     print('File no t found')
# finally:
#     print('Execution Finshed') 

password = input('Enter your password: ')
if password == '':
    raise ValueError('Password cannot be empty')