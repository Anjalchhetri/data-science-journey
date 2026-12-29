# Write a function that finds and returns the highest sales value.

def check(data):
    largest = data[0]

    for i in data:
        if i>largest:
            largest =i

    return largest
sales = [1200, 4500, 800, 6700, 3000]
print("highest sales is ",check(sales))
      