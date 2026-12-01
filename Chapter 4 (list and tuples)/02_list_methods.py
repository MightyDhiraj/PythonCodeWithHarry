# Where string methods creates new string and changes that, 
# List methods other hand modify the existing lists (as mutable)
friends = ["Apple", "Orange", 5, 345.06, False, "Akash", "Rohan"]
print(friends)

friends.append("Harry")
print(friends)

# Other methods

# Sort---
l1 = [1, 34, 62, 2, 6, 11]
l1.sort()
print(l1)

string = ['a', 'b', 'c', 'e', 'd']
string.sort
print(string) # don't work for other than integer

# Reverse
l1.reverse()
print(l1)

# insert
l1.insert(3, 3333)
print(l1)

# pop
# --- delete the element of a particular index and return that also
print(l1.pop(3))
print(l1)

# Remove(element)
l1.remove(62)
friends.remove('Apple')
print(f'\n{l1}')
print(friends)