a = (1, 2, 5, 6) # --- can be called immutable list
print(type(a), "\n")

a = () # --- empty tuple
print(type(a))
a = (1) # wrong--- integer
print(type(a))
a = (1,) # right--- 1 element tuple
print(type(a))

a = (1, 45, 342, 3424, False, "Rohan", "Shivam")
# a[0] = 453 ---wrong

print(a)