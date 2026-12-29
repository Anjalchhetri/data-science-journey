# Write a single function that finds and returns both the lowest and highest temperatures.

def check(data):
    highest=data[0]
    lowest=data[0]
    for i in data:
        if i>highest:
            highest=i

        elif i<lowest:
            lowest=i
            
    return highest,lowest
temperatures = [23, 18, 35, 12, 29, 40, 16]
highest,lowest=check(temperatures)
print("highest temp is", highest)
print("lowesttemp is", lowest)
