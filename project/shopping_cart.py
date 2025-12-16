items = input('What would you like to buy: ')
price = float(input('How much is it: '))
quatity = int(input('How many goods: '))
total= price * quatity
print(f'The total is  {total:.2f}')

# indexing = accessing elements of a sequence using [] (indexing operator)
# [start : end : step]

credit_number = '1234-5678-9012-3456'
last_digits = credit_number[-4:]
print(f'XXXX-XXXX-XXXX-{last_digits}')


# shopping cart program
foods = []
prices = []
total = 0

while True:
    food = input('Enter a food to buy (q to quit): ') 
    if food.lower() == 'q':
        break     
    else:
        price = float(input(f'Enter the price of a {food}: '))
        foods.append(food)
        prices.append(price)

print('.... YOUR CART .....')
for food in foods:
    print(food, end = " ")

for price in prices:
    total += price
print()
print(f'Your total is ${total}')


fruits = ['apple', 'mango', 'orange', 'coconut']
vegetables = ['carrots', 'potatoes']
meats = ['chicken', 'turkey', 'fish']

groceries = [fruits, vegetables, meats]
print(groceries)

for collections in groceries:
    for food in collections:
     print(food)