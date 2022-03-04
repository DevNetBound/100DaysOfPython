

class QuizBrain:
    def __init__(self, q_list):
        self.q_number = 0
        self.q_list = q_list
        ### we now have to record the score
        ### so we add a 'score' attribute
        self.score = 0
        ### its called an 'attribute' because its inside a 'class'
        ### otherwise generally it'll simply be a 'variable'
    
    def still_has_questions(self):
        if self.q_number < len(self.q_list):
        # or 'return self.q_number < len(self.q_list)'
        # its the same thing... the statement will
        # transform to 'True' or 'False', depending on 
        # the input values...
            return True
        else:
            return False

    def next_question(self):
        current_q = self.q_list[self.q_number]
        # the self.q_number is zero. Thats the 
        # number a list always starts with.
        # But we don't want to say 'Q.0 'question' etc etc
        # so we up the value by one,
        self.q_number += 1
        # ...BEFORE it prints it out
        # and because we saved the previous value into 
        # a variable 'current_q', upping the value by 1 
        # won't skip to the next question...
        user_answer = input(f"Q.{self.q_number}: {current_q.text} (True/False): ")
        # question from list index '0' is printed
        # with a the question index number as the # '1'
        ## an input doesn't need to be attached to a variable.
        ## when its not attached. It just pauses the script
        ## then keeps going after anything is inputted.
        ## but we need to check the answers..
        ## so we attach a variable 'user_answer' to the input
        ## so the input can be saved somewhere..
        self.check_answer(user_answer, current_q.answer)
        ## here we learned that when inside a 'Class' the functions
        ## don't have to be in chronological order for it to be called
        ## by other functions... or called and used in general.
        ## self.check_answer is actually defined AFTER its called
        ## and it STILL works!
        pass
    
    def check_answer(self, user_answer, correct_answer):
        ## we added '.lower()' because everything is case sensitive
        ## when in a boolean or 'True/False statement'
        ## by turning all the letters lowercase, makes it
        ## easier to compare, and not get a false negative
        ## simply because a letter was capitalized..
        ## opposite of '.lower()' is '.upper()'
        if user_answer.lower() == correct_answer.lower():
            print("You got it right!")
            ### increasing by +1
            self.score += 1
        else:
            print("That's wrong.")
        print(f"The correct answer was: {correct_answer}")
        print(f"You current score is {self.score}/{self.q_number}")
        #### easy way to skip a line is by 
        # using the '\n' print statement
        print("\n")