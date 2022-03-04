from turtle import Turtle

class Paddle(Turtle):

    def __init__(self, position):
        super().__init__()
        self.create_paddle(position)


    # def player(self, position):
    #     if position == 1:
    #         self.paddle.goto(START_POSITIONS[1])
    #     if position == 2:
    #         self.paddle.goto(START_POSITIONS[0])

    def create_paddle(self, position):
        self.shape("square")
        self.color("white")
        self.shapesize(stretch_len=1, stretch_wid=5)
        self.penup()
        self.goto(position)

    def go_up(self):
        new_y = self.ycor() + 20
        self.goto(self.xcor(), new_y)

    def go_down(self):
        new_y = self.ycor() - 20
        self.goto(self.xcor(), new_y)

