# Dictionary Comprehension
import random
names = ['Alex','Beth','Caroline','Dave','Eleanor','Freddie']

student_score = {student : random.randint(10,100) for student in names}
print(student_score)


passed_students = { students:marks for students,marks in student_score.items() if marks >= 60}
print(passed_students)