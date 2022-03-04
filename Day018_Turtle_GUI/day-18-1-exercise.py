from turtle import Screen, Turtle, _Screen, right

tim = Turtle()
tim.shape("turtle")
tim.color("purple")
# timmy_the_turtle.right(90)
# timmy_the_turtle.forward(90)
# timmy_the_turtle.right(90)
# timmy_the_turtle.forward(90)
# timmy_the_turtle.right(90)
# timmy_the_turtle.forward(90)
# timmy_the_turtle.right(90)
# timmy_the_turtle.forward(90)

for _ in range(4):
    tim.right(90)
    tim.forward(90)

screen = Screen()
screen.exitonclick()
