from random import randint

class train:
    def __init__(self,trainno):
        self.trainno=trainno

    def booking(self,fromm,to):
        print(f"your train no is {self.trainno} and you are travelling from {fromm} to {to}")    

    def getstatus(self):
        print(f"your train no is {self.trainno} and its status is {randint(1,100)}% on time")

    def getfare(self,fromm,to):
            
         print(f"your train no is {self.trainno} and your fare from {fromm} to {to} is {randint(100,1000)}")


t=train(1456)
t.booking("mumbai","delhi")
t.getstatus()
t.getfare("mumbai","delhi")