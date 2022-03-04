from turtle import Turtle, Screen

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
print(name_turtles)

# tim = Turtle(shape='turtle')
# tim.penup()
# tim.goto(-225, -100)

screen.exitonclick()
