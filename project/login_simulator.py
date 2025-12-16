# signup
username = input('Enter your username: ')
password = input('Enter your password: ') 

if len(username) < 8  or len(password) > 4:
    print('Your username cannot be 8 characters')
elif not username.find(' ') == -1:
    print('Your username cannot contain space')
elif not username.isalpha():
    print('Your name cannot have number')
else:
    print(f'Welcome {username}')




# correct_username = 'admin'
# correct_password = 'python124'

# try:
#     username = input('Enter Username: ')
#     password = input('Enter password: ')

#     if username == '' or password == '':
#         raise ValueError('Username or password cannot be empty')
#     if username != correct_username or password != correct_password:
#         raise Exception ('Incorrect Username or Password')
#     print('Login successful! Welcome', username)

# except ValueError as ve:
#     print(ve)

# except Exception as e:
#     print(e)

# finally:
#     print('Login session end. Try again!!! ')


    # if(username):
    #     print('Your username cannot be 8 characters')
    # elif(password):
    #     print('Password must be at lease 4 characters')
    # else:
    #     print('Username and password cannot be empty')