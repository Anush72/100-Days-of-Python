# Dictionary Comprehension
import random
names = ['Alex','Beth','Caroline','Dave','Eleanor','Freddie']

student_score = {student : random.randint(10,100) for student in names}
print(student_score)


passed_students = { students:marks for students,marks in student_score.items() if marks >= 60}
print(passed_students)


# Exercise

sentence = "What is the AirSpeed Velocity of an Unladen Swallow?"
list_of_words = sentence.split()

result = {word: len(word) for word in list_of_words}
print(result)


weather_c = {"Monday": 12, "Tuesday": 14, "Wednesday": 15, "Thursday": 14, "Friday": 21, "Saturday": 22, "Sunday": 24}

weather_f =  {day: (temp * 9/5) + 32 for day,temp in weather_c.items()}

print(weather_f)