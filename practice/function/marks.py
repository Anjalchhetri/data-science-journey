def check(data):
    result=[]
    for i in data:
        if i>0:
            result.append(i)
    return result
prices = [500, -20, 1200, 0, 750, -100, 300]
print("correct price are", check(prices))