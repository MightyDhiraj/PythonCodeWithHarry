# Write a python program to display a user entered name followed by Good Afternoon using
# input() function.

name = input("Enter your name: ")
print(f"Good Afternoon {name}") # f-string --- from pythion 3.6.1
print(f"Good Afternoon {"Dhiraj"}")

print("Good Afternoon {name}") # Wrong--- without f