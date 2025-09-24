students =[
    ("John", 17, 88),
    ("Albert", 18 , 99),
    ("daisy", 17, 89),
    ("Anne", 19, 90),
    ("Gilbert", 18, 100),   
]

#Storing inside dictionary
classroom = {"students": students}

classroom["students"].append(("Speaker", 19, 55))
classroom["students"].remove(("Gilbert", 18, 100))

#finding the highest grade student
highest_grade_student = max(classroom["students"], key=lambda s: s[2])
print("Highest grade student", highest_grade_student)


classroom["students"].sort(key=lambda s: s[2], reverse=True)
print(classroom)