# Can you change the self-parameter inside a class to something else (say "harry"). Try changing self to "slf" or "harry" and see the effects

# Write a class Train which has methods to book a ticket, and get status(no of seats) and get fare information fo train running under Bangladesh Railways. 

from random import randint
class Train:
    def __init__(slf, trainNo):  # if self is changed to slf nothing will happen because both are same we are just  giving a name to the parameter/ argument
        slf.trainNo = trainNo

    def book(harry, fro, to):    # same here. but its not good practice due to weakening of readability
        print(f"Ticket is booked in train no: {harry.trainNo} from {fro} to {to}")
        

    def getStatus(self):
        print(f"Train no: {self.trainNo} is running on time")
        pass

    def getFare(self, fro, to):
        print(f"Ticket f in train no: {self.trainNo} form {fro} to {to} is {randint(222, 5555)}")

t = Train(12399)
t.book("Khulna", "Dhaka")
t.getStatus()
t.getFare("Khulna", "Dhaka")