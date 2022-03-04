from turtle import Turtle

ALIGNMENT = 'center'
FONT = ('Arial', 8, 'normal')

class Scoreboard(Turtle):
    def __init__(self):
        self.score = 0
        super().__init__()
        self.penup()
        self.ht()
        self.color("white")
    
    #def score_board(self, points)
    def score_board(self):
        self.goto((0,280))
        # self.write(f"SCORE: {self.score}", move=False, align='center', font=('Arial', 8, 'normal'))
        self.update_scoreboard()

    def update_scoreboard(self):
        self.write(f"SCORE: {self.score}", move=False, align=ALIGNMENT, font=FONT)

    def game_over(self):
        self.goto(0, 0)
        self.write('GAME OVER', align=ALIGNMENT, font=FONT)

    #another way to keep everything in the function
    def increase_score(self):
        self.score += 1
        # self.write(f"SCORE: {self.score}", move=False, align='center', font=('Arial', 8, 'normal'))
        self.clear()
        self.update_scoreboard()
