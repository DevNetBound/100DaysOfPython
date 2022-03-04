from turtle import Turtle

from pathlib import Path
cd = Path(__file__).parent

ALIGNMENT = 'center'
FONT = ('Arial', 8, 'normal')

class Scoreboard(Turtle):

    def __init__(self):
        super().__init__()
        self.score = 0
        # for ./high_score.txt to work.
        # the working directory(wd) must be the location of the main.py file
        # you can check your working directory by opening the 'terminal' for
        # your IDE: VsCode or PyCharm, either/or, or whatever we decide to use
        # and if its not in the right wd, then use 'cd ..' or 'cd' plus the
        # location of the working directory for it to work
        with open('../../../../Desktop/high_score.txt', 'r') as HIGH_SCORE:
            # '../../../high_score.txt' is...
            # Documents\100daysofpython\Day024\day-24-3-exercise
            # going up from exercise folder to the Documents folder
            # where we copied the high_score.txt file
            self.high_score = int(HIGH_SCORE.read())
        self.penup()
        self.ht()
        self.color("white")
    
    #def score_board(self, points)
    def score_board(self):
        self.goto((0,280))
        # self.write(f"SCORE: {self.score}", move=False, align='center', font=('Arial', 8, 'normal'))
        self.update_scoreboard()

    def update_scoreboard(self):
        self.clear()
        self.write(f"Score: {self.score} High Score: {self.high_score}", move=False, align=ALIGNMENT, font=FONT)

    def reset(self):
        if self.score > self.high_score:
            self.high_score = self.score
            with open('../../../high_score.txt', mode='w') as HIGH_SCORE:
                HIGH_SCORE.write(f"{self.high_score}")
        self.score = 0
        self.update_scoreboard()

    # def game_over(self):
    #     self.goto(0, 0)
    #     self.write('GAME OVER', align=ALIGNMENT, font=FONT)

    #another way to keep everything in the function
    def increase_score(self):
        self.score += 1
        # self.write(f"SCORE: {self.score}", move=False, align='center', font=('Arial', 8, 'normal'))
        # self.clear()
        self.update_scoreboard()
