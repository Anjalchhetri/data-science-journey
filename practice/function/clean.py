# Write a single function that returns:
# - A list of valid sales.
# - The average of valid sales.
# - The number of invalid transactions.

def check(data):
    result=[]
    total=0
    avg=0
    count=0
    for i in data:
        if i is None or i==0 or i<0:
            count+=1
        elif i is not None and i>0 :
            total+=i
            result.append(i)
    avg=total/len(result)
    return total,avg,result,count
sales = [1200, None, -50, 800, 0, 2000, None, 500]
total,avg,result,count=check(sales)
print("list of valid sale", result)
print("total sales is ", total)
print("average sales is ", avg)
print("number of invalid transaction ", count)

            