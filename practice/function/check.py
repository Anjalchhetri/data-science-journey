# Check whether a number is positive or negative, including zero

def check(n):
    if n>0:
        return "positive"
    elif n<0:
        return "negative"
    else:
        return "zero"
n=int(input("enter a number"))
print("number is :", check(n))