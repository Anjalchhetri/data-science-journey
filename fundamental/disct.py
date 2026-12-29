# Write a program to store a student's subject marks and calculate the total and average.
student={
    "math":40,
    "opt":60,
    "science":60,
    "social":50
}
total=sum(student.values())
avg=total/4
print("total:",total)
print("average:",avg)