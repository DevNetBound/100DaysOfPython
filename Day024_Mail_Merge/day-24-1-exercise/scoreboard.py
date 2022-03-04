from turtle import Turtle

ALIGNMENT = 'center'
FONT = ('Arial', 8, 'normal')

class Scoreboard(Turtle):

    def __init__(self):
        super().__init__()
        self.score = 0
        self.high_score = 0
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
