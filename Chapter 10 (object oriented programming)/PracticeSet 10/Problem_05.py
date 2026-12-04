# Write a class Train which has methods to book a ticket, and get status(no of seats) and get fare information fo train running under Bangladesh Railways. 

from random import randint
class Train:
    def __init__(self, trainNo):
        self.trainNo = trainNo

    def book(self, fro, to):
        print(f"Ticket is booked in train no: {self.trainNo} from {fro} to {to}")
        

    def getStatus(self):
        print(f"Train no: {self.trainNo} is running on time")
        pass

    def getFare(self, fro, to):
        print(f"Ticket f in train no: {self.trainNo} form {fro} to {to} is {randint(222, 5555)}")

t = Train(12399)
t.book("Khulna", "Dhaka")
t.getStatus()
t.getFare("Khulna", "Dhaka")