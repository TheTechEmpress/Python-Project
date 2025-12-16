first_name = 'Peter'
print(first_name)

# multiple variables in one line
firstname, age, class_name = 'Abisola', 10, 'Primary 4'
print(class_name)

# one value to multiple variables
x = y = z = 'Orange'
print(y)

# You can also use the + operator to output multiple variables:
x = 'Lilian '
y = 'is '
z = 'a student'
print(x + y + z)

word = "it's a great day"
print(word.capitalize())

fact = 'Java is fun'
print(fact.replace('Java', 'Python'))

school = 'Lasu'
level = '100'
print('The name of my school is ' + school + ' and I am in ' + level + ' level')
print(f"The name of my school is {school} and I am in {level} level")

# intergers
age = 36
print(f"I am {age} years old")


# type conversion
x = 5
y = (int ('10'))
print(x+ y)

# input
# name = input('Please enter your name: ')
# print('Hello ' + name + ', how are you?')

# operators and expression
# print(3 + 3)

# print(20 == 20)
# print(3 != 3)
# print(5 > 2)
# print(5 < 2)

print ((3 == 3) and (1 > 4) and (1 < 4))
print ((3 == 3) or (1 > 4) or (1 < 4))

x = 41
if x > 10:
  print("Above ten,")
  if x > 20:
    print("and also above 20!")
else:
    print("but not above 20.")

# loop

i = 1
while i < 10:
   print(i)
   i += 1
