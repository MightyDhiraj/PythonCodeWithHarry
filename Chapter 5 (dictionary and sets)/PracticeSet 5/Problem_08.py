# If languages of two friends are same; what will happen to the program in problem 6?

# Create an empty dictionary. Allow 4 friends to enter their favorite language as value 
# and use key as their names. 
# Assume that the names are unique.


# There is no priblem or change if the values are same the main factor here is identifiers(keys).
# Identifiers cannot be same.

d = {}

name = input("Enter friends name: ")
lang = input("Enter Language name: ")
d.update({name: lang})

name = input("Enter friends name: ")
lang = input("Enter Language name: ")
d.update({name: lang})

name = input("Enter friends'  name: ")
lang = input("Enter Language name: ")
d.update({name: lang})

name = input("Enter friends name: ")
lang = input("Enter Language name: ")
d.update({name: lang})

print(d)