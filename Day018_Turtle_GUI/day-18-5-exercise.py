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

for _ in range(60):
    # tim.pensize(15)
    tim.color(random_color())
    tim.circle(100)
    tim.right(6)


screen = Screen()
screen.exitonclick()

########### Challenge 5 - Spirograph ########
#
# def draw_spirograph(size_of_gap):
#     for _ in range(int(360 / size_of_gap)):
#         tim.color(random_color())
#         tim.circle(100)
#         tim.setheading(tim.heading() + size_of_gap)
#
# draw_spirograph(5)


