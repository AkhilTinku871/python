from random import randint

class Train:
    def __init__(self,trainno):
        self.trainno=trainno
    def book(self,fro,to):
        print(f"ticket is booked{self.trainno} from {fro} to {to}")
    def getstatus(self):
        print(f"train no:{self.trainno} is running successfully")
    def getfare(self,fro,to):
        print(f"ticket fare in train no:{self.trainno} from {fro} to {to} is {randint(222,5555)}")
t=Train(12399)
t.book("rampur","delhi")
t.getstatus()
t.getfare("hyderabad","warangal")