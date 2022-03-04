FONT = ("Courier", 24, "normal")
ALIGNMENT = 'center'

from turtle import Turtle


class Scoreboard(Turtle):
    def __init__(self):
        super().__init__()
        self.penup()
        self.ht()
        self.level = 0
        self.update_scoreboard()

    def update_scoreboard(self):
        self.clear()
        self.goto(-280, 240)
        self.write(f"Level: {self.level}", align="left", font=("Courier", 20, "normal"))

    def update_level(self):
        self.update_scoreboard

    def increase_level(self):
        self.level += 1
        self.update_level()

    def game_over(self):
        self.ht()
        self.goto(0, 0)
        self.write('GAME OVER', align=ALIGNMENT, font=FONT)