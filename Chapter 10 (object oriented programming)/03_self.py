class Employee:
    name = "Harry"
    language = "Py" # this is a class attribute
    salary = 1200000
    def getInfo(self):
        print(f"The language is {self.language}. The salary is {self.salary}.")

    # def greet(self):  # ---argument is must
    #     print("Good morning.")

    @staticmethod  # greet is a staticmethod and it doed not need an object like self which was passing the object Harry.
    def greet():  # ---argument is not necessarry
        print("Good morning.")

harry = Employee()
harry.language =  "Javascript"  # this is an instance attribute

harry.getInfo()  #--- Employee.getInfo(harry)
