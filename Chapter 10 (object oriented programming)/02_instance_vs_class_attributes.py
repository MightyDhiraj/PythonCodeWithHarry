class Employee:
    name = "Harry"
    language = "Py" # this is a class attribute
    salary = 1200000

harry = Employee()
harry.language =  "Javascript"  # this is an instance attribute
print(harry.language, harry.salary)

# instance attributes, take preference over class attributes 
# during assignment & retrival