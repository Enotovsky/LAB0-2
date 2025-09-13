student = {"name": "Timur", "age": 19, "course": 2, "grades": [4, 5, 3, 5, 4]}
print("Имя:", student["name"])
print("Курс:", student["course"])
avg = sum(student["grades"]) / len(student["grades"])
print("Средний балл:", avg)
student["grades"].append(5)
print(student["grades"])
