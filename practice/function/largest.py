# 3	Find the largest of three numbers

def largest(a,b,c):
    if a>=b and a>=c:
        return a
    elif b>=a and b>=c:
       return b
    else:
       return c
a=int(input("enter 1st number"))
b=int(input("enter 2st number"))
c=int(input("enter 3st number"))
print(largest(a,b,c))
    