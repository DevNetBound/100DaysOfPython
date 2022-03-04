names = ['Alex', 'Beth', 'Caroline', 'Dave', 'Eleanor', 'Freddie'] 
import random 
student_scores = {student:random.randint(1, 100) for student in names}

# MY FIRST TRY
# passed_students = {k:v for student in student_scores if student_scores[student] >= 70 }

# MY SECOND TRY 
# passed_students = {student for student in student_scores if student_scores[student] >= 70 }

# print(passed_students)

# MY THIRD TRY (it works, however, there is a better way)
passed_students = {student:student_scores[student] for student in student_scores if student_scores[student] >= 70 }

print(passed_students)

# A SOLUTION PROVIDED
passed_students = {student:score for (student, score) in student_scores.items() if score >= 60 }

print(passed_students)



