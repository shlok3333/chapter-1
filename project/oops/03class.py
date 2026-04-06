class calculator:
    def __init__(self,n):
        self.n=n

    def square(self):
        print(f"the square of {self.n*self.n}")

    def cube(self):
        print(f"the cube of {self.n*self.n*self.n}")
        
    def squareroot(self):    
        print(f"the square root of {self.n**0.5}")


a=calculator(float(input("enter a number ")))
a.square()
a.cube()
a.squareroot()