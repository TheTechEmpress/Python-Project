# variables
_x = 54
first_name = 'Abisola'
carName = 'Toyota'

# print(first_name[7])
print(len(first_name))
# print(first_name9)

# mutiple variables
x, y, z = 'Orange', 'Banana', 'Cherry'
print(x, y, z)


# # one value to multiple variables
x = y = z = 'Apple'
print(z)

# # You can also use the + operator to output multiple variables:
x = 'Lilian'
y = 'is'
z = 'a student'
print(x + y + z)

word = "It's a great day"
print(word.upper())


a = " Hello, World! "
print(a) 

a = "Hello, World!"
print(a.replace("H", "J"))

a = 'Python is fun'

a = "Hello, country!"
print(a.split(",")) 

# format strings
age = 36
txt = f"My name is John, I am  {age} years old"
print(txt)

firstName = 'Abisola'
age = 10
country = 'Nigeria'
txt = f"My name is {firstName}, I am {age} years old and I live in {country}."
print(txt)

price = 59
txt = f"The price is {price:.2f} dollars"
print(txt)

txt = f"The price is {20 * 59 :.3f} dollars"
print(txt)


word = 'This\'s my bag'
print(word)


number = int(input('Enter a number: '))
for i in range(1,11):
    result = number * i
    print(f"{number} X {i} = {result}" )