from question_model import Question
from data import question_data, question_data2
from quiz_brain import QuizBrain

question_bank = []

for questionX in question_data2:
    ############# text -> question AND answer -> correct_answer
    new_q = Question(questionX['question'], questionX['correct_answer'])
    question_bank.append(new_q)

# print(question_bank[0].answer)

quiz = QuizBrain(question_bank)

while quiz.still_has_questions():
    quiz.next_question()

print("You've completed the quiz.")
print(f"Your final score was: {quiz.score}/{quiz.q_number}")