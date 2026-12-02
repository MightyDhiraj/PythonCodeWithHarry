# Write a program which finds out whether a given name is present in a list or not. 

# in KeyWord also work in List
l = ["Harry", "Rohan", "Shubham", "Divya"]

name  = input("Enter your name: ")

if(name in l):
    print("Your name is in list.")

else:
    print("Your name is not in the list.")