students = [
    {
        "id": 101,
        "name": "  ram sharma ",
        "city": "Kathmandu",
        "scores": [80, 75, 90]
    },
    {
        "id": 102,
        "name": " SITA THAPA ",
        "city": "Pokhara",
        "scores": [65, -10, 85]
    },
    {
        "id": 103,
        "name": "hari kc",
        "city": "Kathmandu",
        "scores": [45, 55, 60]
    },
    {
        "id": 104,
        "name": "   ",
        "city": "Butwal",
        "scores": [90, 110, 80]
    },
    {
        "id": 105,
        "name": " gita rana ",
        "city": "Pokhara",
        "scores": [95, 85, 90]
    }
]
result={}

clean_names=[i["name"].strip().title() if i["name"].strip() else "unknown" for i in students]

cities={i["city"] for i in students}

for i in students:
    valid=[j for j in i["scores"] if j>=0 and j<=100]
    avg=sum(valid)/len(valid)
    result[i["id"]]=round(avg,2)

high_performing_student={k:v for k,v in result.items() if v>=80 } 

valid_scores=[j for i in students for j in i["scores"] if j>=0 and j<=100]
total_scores=[j for i in students for j in i["scores"]]

average_score=sum(valid_scores)/len(valid_scores)

print(clean_names)
print(cities)
print(average_score)
print(valid_scores)
print(total_scores)
print(result)
print(high_performing_student)

print("=====================STUDENT PERFORMANCE REPORT===================")
totalstudents=len(students)
print("total students",totalstudents)
unique_city=len(cities)
print("unique cities",unique_city)
print("valid scores",len(valid_scores))
print("invalid scores",len(total_scores)-len(valid_scores))
print("highest scores",max(valid_scores))
print("lowest scores",min(valid_scores))
print("overall average",round(average_score,2))
print("highest performing student",len(high_performing_student))
print("=====================================================================")



