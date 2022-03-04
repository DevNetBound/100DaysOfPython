from turtle import Screen, Turtle, right
import random
tim = Turtle()
tim.shape("turtle")
tim.speed(0)
turning = [0, 90, 180, 270]
colors = ['red', 'orange', 'yellow', 'green', 'blue', 'indigo', 'violet', 'brown', 'black', ]

steps = 100

while steps > 0:
    tim.pensize(15)
    tim.setheading(random.choice(turning))
    tim.color(random.choice(colors))
    tim.forward(25)
    steps -= 1

screen = Screen()
screen.exitonclick()