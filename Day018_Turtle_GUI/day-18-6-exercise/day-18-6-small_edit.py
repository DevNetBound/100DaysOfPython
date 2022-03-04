from turtle import Screen, Turtle, right, colormode
import random
tim = Turtle()
tim.shape("turtle")
tim.speed(0)
turning = [0, 90, 180, 270]
colormode(255)


def random_color():
    r = random.randint(0, 255)
    g = random.randint(0, 255)
    b = random.randint(0, 255)
    return r, g, b

steps = 100

while steps > 0:
    tim.pensize(25)
    tim.setheading(random.choice(turning))
    tim.color(random_color())
    tim.forward(1)
    tim.penup()
    tim.forward(50)
    tim.pendown()
    steps -= 1

screen = Screen()
screen.exitonclick()