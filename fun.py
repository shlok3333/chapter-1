def good_day():
    print("have a  good day :"+name)
name=input("What is your name? ")
good_day()

def mac(a,b,c):
    if(a>b and a>c):
        print(a," is the greatest number")
    elif(b>a and b>c):
        print(b," is the greatest number")
    else:
        print(c," is the greatest number")

n=int(input("Enter first number: "))
m=int(input("Enter second number: "))
o=int(input("Enter third number: ")) 

mac(n,m,o)