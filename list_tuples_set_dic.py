# # lists 
# my_list = ['banana', 'pawpaw', 45, 'apple', 63, 'mango', 20, 'cherry', 'carrot', 'pawpaw']
# print(my_list)
# print(type(my_list))
# print(my_list[5])

# my_list[3] ='Orange'
# print(my_list)
# print(len(my_list))

# print(type(my_list))

# thislist = ["apple", "banana", "cherry", "orange", "kiwi", "mango"]
# print(thislist[4:])

# thislist = ["apple", "banana", "cherry", "orange", "kiwi", "melon", "mango"]
# thislist.append('pawpaw')
# print(thislist)
# print(thislist[:4])

# thislist = ["apple", "banana", "cherry"]
# thislist.insert(1, "orange")
# print(thislist)

# thislist = ["apple", "banana", "cherry"]
# tropical = ["mango", "pineapple", "papaya"]
# thislist.extend(tropical)
# print(thislist)


# thislist = ["apple", "banana", "cherry", "orange", "kiwi", "mango"]
# thislist.remove("banana")
# print(thislist)

# thislist.pop()
# print(thislist(3))

# fruits = ["apple", "banana", "cherry", "orange", "kiwi", "mango", 'cherry']
# fruits.clear()
# fruits.sort()
# fruits.reverse()
# print(fruits)



# # tuples
# thistuple = ("apple", "banana", 69, "cherry", 'apple')
# print(thistuple[3])
# print(type(thistuple))

# thistuple = ("apple", "banana", "cherry", "orange", "kiwi", "melon", "mango")
# print(thistuple[4:])

# thistuple.remove('kiwi')
# print(thistuple)


# sets are unordered, unchangable and dont allow duplicate values
# myfruits = {"apple", "carrot", "apple", "mango", 'cherry'}
# print("kiwi" in myfruits)
# print(len(myfruits))

# thisset = {"apple", "banana", "cherry"}
# for x in thisset:
#   print(x)

thisset = {"apple", "banana", "cherry"}
thisset.add('watermelon')
print(thisset)

# print("banana" not in thisset)