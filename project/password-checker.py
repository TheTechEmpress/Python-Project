# strength checker

def check_password(password):
    strength = 0

    if len(password) >= 8:
        strength += 1
    if any(char.islower() for char in password):
        strength += 1
    if any(char.isupper() for char in password):
        strength += 1
    if any(char.isdigit() for char in password):
        strength += 1
    if any(char in "~!@#$%^&*()_+={}|:?/<>,." for char in password):
        strength += 1
    if strength == 5:
        return 'Very Strong'
    elif strength == 4:
        return 'Strong'
    elif strength == 3:
        return 'Moderate'
    elif strength == 2:
        return 'Weak'
    else:
        return 'Very Weak'
    
password = input('Enter your password: ')
strength = check_password(password) 
print(f'Password strength: {strength}')