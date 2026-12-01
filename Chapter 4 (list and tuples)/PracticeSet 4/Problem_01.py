# Write a program to store seven fruits in a list entered by the user.

fruits = []

# without using for loop

# f = input("Enter Fruit's name: ")
# fruits.append(f)
# f = input("Enter Fruit's name: ")
# fruits.append(f)
# f = input("Enter Fruit's name: ")
# fruits.append(f)
# f = input("Enter Fruit's name: ")
# fruits.append(f)
# f = input("Enter Fruit's name: ")
# fruits.append(f)
# f = input("Enter Fruit's name: ")
# fruits.append(f)
# f = input("Enter Fruit's name: ")
# fruits.append(f)

# print(fruits)


## using for loop
for i in range(7):
    f = input("Enter Fruit's name: ")
    fruits.append(f)
    
print(fruits)