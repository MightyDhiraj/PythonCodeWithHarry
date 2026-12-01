d = {} # ---empty dictionary
marks = {               
    "Harry": 100,                      # List of key-value pairs
    "Shubham": 56,
    "Shubham": 5, # --- key works like variable so 1st value is omitted if a second value is assigned
    "Rohan": 23
}

# items
    #--- gives a list of key-value in tuple format
print(marks.items())

# keys
print(marks.keys())

# values
print(marks.values())

# update
    #--- updates values, and adds unknown key-value pairs
marks.update({"Harry": 99, "Renuka": 100})
print(marks)

# get
print(f"\n{marks.get("Harry")}")
print(f"{marks.get("Shivika")}\n")

# difference between get and key:
print(marks.get("Harry2")) #--- none
# print(marks["Harry2"]) #--- error

# pop 
    # ---removes the specified key and returns the corrensponding value. if not found then return the default value
print("")
print(marks.pop("Harry", 22))
print(marks.pop("Harry2", 22)) # --- 22 is default value to return if no match is found
print(marks)

# pop item 
    # ---same, only diff. ---> return key-value pair instead of only value
    #                     ---> remove from the last
    # LIFO order 
print(marks.popitem())
print(marks)