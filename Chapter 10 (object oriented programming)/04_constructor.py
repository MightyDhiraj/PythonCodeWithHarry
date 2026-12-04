class Employee:
    name = "Harry"
    language = "Py" 
    salary = 1200000

    def __init__(self, name, salary, language):  #--- dunder method which is autometically called
        self.name = name
        self.salary = salary
        self.language = language
        print("I am creating an object")
    
    def getInfo(self):
        print(f"The language is {self.language}. The salary is {self.salary}.")

    @staticmethod 
    def greet(): 
        print("Good morning.")

harry = Employee("Harry", 1300000, "Javascript")  #---When you will create an object the init dunder method is autometically called
print(harry.name, harry.salary, harry.language)

# rohan = Employee()