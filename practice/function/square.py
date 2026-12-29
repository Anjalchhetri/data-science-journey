def divisible(n):
    result=[]
    for i in range (1,n+1):
        if i%3 == 0 and i%5==0 :
            square=i**2
            result.append(square)
    return result
n=int(input("enter a number"))
print("list ", divisible(n))