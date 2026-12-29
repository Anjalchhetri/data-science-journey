# Program 5: Calculate factorial
n=int(input("enter a number"))
fact=1
for i in range(1,n+1):
    fact=fact*i
print(f"factorial of {n} is ",fact)

# Program 6: Calculate the sum of list elements

li=[1,2,3,4,5]
sum=0
for i in li:
    sum+=i

print(sum)