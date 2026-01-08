students = [ ("Aryan", {"Maths": 100, "DSA": 100, "Python": 100}),("Riya", {"Math": 92, "Python": 89, "DSA": 91}),
    ("Karan", {"Math": 70, "Python": 75, "DSA": 72}),
    ("Neha", {"Math": 95, "Python": 93, "DSA": 96})
]
def total_marks(marks):
    return sum(marks.values())
def sort_students(data, key_func):
    return sorted(data, key = key_func, reverse = True)
sorted_students = sort_students(students, lambda student: total_marks(student[1]))
print("🏆 Student Rankings:\n")
for rank, student in enumerate(sorted_students, start =1):
    name = student[0]
    marks = student[1]
    print(rank, name, "Total:", total_marks(marks))
toppers = [
    name for name, marks in students
    if total_marks(marks) >= 270
]

print("\n🎯 Toppers:", toppers)

