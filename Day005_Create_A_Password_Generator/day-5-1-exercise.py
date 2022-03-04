# 🚨 Don't change the code below 👇
student_heights = input("Input a list of student heights ").split()
for n in range(0, len(student_heights)):
  student_heights[n] = int(student_heights[n])
# 🚨 Don't change the code above 👆



#Write your code below this row 👇

print(f"\nThe list of student heights are:\n{student_heights}\n")

total = 0

for height in student_heights:
    total += height

print(f"The sum of all the heights is: \n{total}\n")
print(f"The total number of heights listed is: \n{n+1}\n")

average = total/(n+1)

print(f"The average height rounded to the nearest whole number is: \n{round(average)}\n")
# When inputting student heights, only use a space, no commas.

#solution below

# # below is essentially how "sum(student_heights)" works
# total_height = 0
# for height in student_heights:
#     total_height += height
# # print(total_height)
#
# # below is essentially how the "len(students_heights)" works
# # the loop is going to run as many times as their are students in the students_height list
#
# number_of_students = 0
# for student in student_heights:
#     number_of_students += 1
# # print(number_of_students)
#
# average_height = round(total_height / number_of_students)
# print(average_height)


