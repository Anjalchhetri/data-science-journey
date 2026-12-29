# Generate a Fibonacci sequence

def fibo(n):
    a=0
    b=1
    e=[]
    for i in range(n):
        e.append(a)
        a,b=b,a+b
    return e
n=int(input("enter a number"))
print("series is ", fibo(n))
