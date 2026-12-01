name = "Harry"
name = 'Harry'
name = """Harry"""  
# Strings are immutable in Python, meaning once they are created, they cannot be changed.

# Strings can be slices using the slice operator []. 
# forward counting starts at 0, and backward counting starts at -1. [0,1,2,...] [-1,-2,-3,...]

nameshort = name[0:3]  # start from index 0 all the way till 3 (excluding 3)
print(nameshort)  # Output: Har

character1 = name[1]
print(character1)