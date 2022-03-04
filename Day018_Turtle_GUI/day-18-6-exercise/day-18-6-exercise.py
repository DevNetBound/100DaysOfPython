from turtle import Screen, Turtle, right, colormode
import random
import colorgram
#
# class Color:
#     def __init__(self, image, num_paint=12):
#         self.palette = colorgram.extract(image, num_paint)
#
#     def rgb(self):
#         colors = []
#         for i in self.palette:
#             # colors.append((i.rgb[0], i.rgb[1], i.rgb[2]))
#             colors.append((i.rgb.r, i.rgb.g, i.rgb.b))
#
#         return colors
#
# hirst = Color('image.jpg')
#
# print(hirst.rgb())
# colormode is used so we can use (xxx, xxx, xxx) format for colors
colormode(255)

tim = Turtle()
tim.shape("turtle")
tim.speed(10)
color_list = [
    (202, 164, 110), (236, 239, 243), (149, 75, 50), (222, 201, 136),
    (53, 93, 123), (170, 154, 41), (138, 31, 20), (134, 163, 184),
    (197, 92, 73)
]



tim.hideturtle()
# move tim to a better starting position
tim.penup()
tim.back(250)
tim.right(90)
tim.forward(250)
tim.left(90)
# tim.pendown()

# this dot art is made using the dot function
for _ in range(10):
    for _ in range(10):
        tim.dot(20, random.choice(color_list))
        tim.forward(50)
    tim.left(90)
    tim.forward(50)
    tim.left(90)
    tim.forward(500)
    tim.left(180)


# # this dot art is made without using the dot function
# for _ in range(10):
#     for _ in range(10):
#         tim.pensize(25)
#         tim.pencolor((random.choice(color_list)))
#         tim.forward(0)
#         # tim.penup()
#         tim.forward(50)
#         # tim.pendown()
#     # tim.penup()
#     tim.left(90)
#     tim.forward(50)
#     tim.left(90)
#     tim.forward(500)
#     tim.left(180)
#     tim.pendown()

screen = Screen()
screen.exitonclick()
