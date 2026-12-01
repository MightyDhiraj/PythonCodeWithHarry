# Check that a tuple cannot be changed in Python

a = (34, 234, "Dhiraj")

a[2] = "Suraj"
# code running error:
# TypeError: 'tuple' object does not support item assignment
# Because tuples are immutable