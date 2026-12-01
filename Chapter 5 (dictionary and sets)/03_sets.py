# properties of sets
#     1. Sets are unordered => Element's order doesn't matter
#     2. Sets are unindexed => Cannot access elements by Index
#     3. There is no way to change items in sets
#     4. Sets cannot contain duplicate values


e = set() # ---empty set,not e = {} as it create an empty dictionary

s = {1, 5, 32, 54, 5, 5, 5}

# doesn't maintain order so use list if needed
# duplicate values are trunked
print(s)
print(type(s))

print("")

# also can be used differnt datatypes
s = {1, 5, 32, 54, 5, 5, 5, "Harry"}
print(s)
print(type(s))

