# Calculate the sum of first n natural numbers
def natural(n):
    total=0
    for i in range(1,n+1):
        total= total+i
    return total
n=int(input("enter a number"))
print("the sum is:",natural(n))