# 🚨 Don't change the code below 👇
student_scores = input("Input a list of student scores ").split()
for n in range(0, len(student_scores)):
  student_scores[n] = int(student_scores[n])
print(student_scores)
# 🚨 Don't change the code above 👆

#Write your code below this row 👇

hscore = 0

# a score from the list of student_scores is compared against the hscore.
# if the score is higher than the hscore then score becomes the new hscore
# example: score is more than score then hscore = score
# and repeat the process until the loop goes through all the numbers

for score in student_scores:
    if hscore < score:
        hscore = score
print(f"The highest score in the class is: {hscore}")


# solution below
# highest_score = 0
# for score in student_scores:
#     if score > highest_score:
#         highest_score = score
# print(f"The highest score in the class is: {highest_score}")