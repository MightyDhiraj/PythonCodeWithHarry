marks = {               
    "Harry": 100,                      # List of key-value pairs
    "Shubham": 56,
    "Shubham": 5, # --- key works like variable so 1st value is omitted if a second value is assigned
    "Rohan": 23
}

print(marks, type(marks))

# print(marks[0]) #--- KeyError syntax: marks[key]
print(marks["Shubham"])

# properties of python dictionaries:
#     1. it is unordered
#     2. it is mutable 
#     3. it is indexed
#     4. cannot contain duplicate keys. ***