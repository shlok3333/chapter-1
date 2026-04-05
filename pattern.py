n=int(input("Enter a row: "))
for i in range(1,n+1):
    print(" "*(n-i),end="")
    print("*"*(2*i-1),end="")
    print("")

n=int(input("Enter a row: "))
for i in range(1,n+1):
    print("*"*i)
   

def pattern(n):
    if(n==0):
        return
    print("*" * n)
    pattern(n-1)

n=int(input("Enter a row: "))
pattern(n)