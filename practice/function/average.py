# Write a function that calculates and returns the average marks.


def check(data):
    total=0
    avg=0
    for i in data:
        total+=i
    avg=total/len(data)
    return avg

marks = [80, 65, 90, 45, 70]
print("average marks: ", check(marks))