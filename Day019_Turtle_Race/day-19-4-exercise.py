import turtle
from turtle import Turtle, Screen
import random

is_race_on = False
screen = Screen()
screen.setup(width=500, height=400)
user_bet = screen.textinput(title='Make your bet', prompt='Which turtle will win the race? Enter a color: ')
color = ['red', 'orange', 'yellow', 'green', 'blue', 'indigo', 'violet']
name_turtles = ['tim', 'tom', 'jack', 'jill', 'james', 'jingle', 'sally']

location = -100
for i in range(len(name_turtles)):
    name_turtles[i] = Turtle(shape='turtle')
    name_turtles[i].color(color[i])
    name_turtles[i].penup()
    name_turtles[i].goto(-225, location)
    name_turtles[i].color(color[i])
    location += 28

if user_bet:
    is_race_on = True

while is_race_on:

    for turtle in name_turtles:
        if turtle.xcor() > 230:
            is_race_on = False
            winning_color = turtle.pencolor()
            if winning_color == user_bet:
                print(f"You've won! The {winning_color} turtle is the winner!")
            else:
                print(f"You've lost! The {winning_color} turtle is the winner!")
        rand_distance = random.randint(0, 10)
        turtle.forward(rand_distance)

# tim = Turtle(shape='turtle')
# tim.penup()
# tim.goto(-225, -100)

screen.exitonclick()
