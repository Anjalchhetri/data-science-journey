# Write a single function that calculates and returns:
# - Total number of passed students.
# - Total number of failed students.
# - Average marks of all students.
# A student passes if their marks are 40 or above.

def check(data):
    count=0
    count2=0
    total=0
    avg=0
    for i in data:
        total+=i
        if i>=40:
            count+=1
        elif i<=40:
            count2+=1

    avg=total/len(data)
    return total,avg,count,count2
marks = [85, 32, 76, 40, 92, 25, 68, 38]
total,avg,count,count2=check(marks)
print("the total marks is", total)
print("the avg marks is", avg)
print("the passed student are", count)
print("the failed student are", count2)
