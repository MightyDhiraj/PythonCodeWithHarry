friends = ["Apple", "Orange", 5, 345.06, False, "Akash", "Rohan"] # any datatypes
# Lists are not immutable

print(friends[0])

friends[0] = "Grapes" # unlike strings lists are mutable
print(friends[0])

# lists can also be sliced
print(friends[0:6:2])
