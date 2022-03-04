from turtle import Screen, Turtle, right
import random
tim = Turtle()
tim.shape("turtle")
tim.speed(0)

colors = ['red', 'orange', 'yellow', 'green', 'blue', 'indigo', 'violet', 'brown', 'black', ]

for _ in range(120):
    for _ in range(1):
        tim.forward(2)
        tim.penup()
        tim.forward(2)
        tim.pendown()
    tim.right(3)


def draw_shape(sides):
    angle = 360 / sides
    for _ in range(sides):
        tim.forward(100)
        tim.right(angle)


for shape_side_n in range(3, 11):
    tim.color(random.choice(colors))
    draw_shape(shape_side_n)

# while sides < 13:
#     for _ in range(sides):
#         tim.color("purple")
#         tim.right(angle)
#         tim.forward(100)

# for _ in range(4):
#     tim.color("red")
#     tim.right(90)
#     tim.forward(100)
# for _ in range(5):
#     tim.color("orange")
#     tim.right(72)
#     tim.forward(100)
# for _ in range(6):
#     tim.color("yellow")
#     tim.right(60)
#     tim.forward(100)
# for _ in range(7):
#     tim.color("green")
#     tim.right(360/7)
#     tim.forward(100)
# for _ in range(8):
#     tim.color("blue")
#     tim.right(360/8)
#     tim.forward(100)
# for _ in range(9):
#     tim.color("indigo")
#     tim.right(360/9)
#     tim.forward(100)
# for _ in range(10):
#     tim.color("violet")
#     tim.right(36)
#     tim.forward(100)
# for _ in range(11):
#     tim.color("brown")
#     tim.right(360/11)
#     tim.forward(100)
# for _ in range(12):
#     tim.color("black")
#     tim.right(360/12)
#     tim.forward(100)
#

# import turtle as t
#
# tim = t.Turtle()




screen = Screen()
screen.exitonclick()


