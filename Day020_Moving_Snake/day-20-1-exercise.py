from turtle import Screen, Turtle, pos

import time

screen = Screen()
screen.setup(width=600, height=600)
screen.bgcolor("black")
screen.title("My Snake Game")

screen.tracer(0)

start_positions = [(0, 0), (-20, 0), (-40, 0)]
 
segments = []

#Create 3 turtles
for position in start_positions:
    new_turtle = Turtle(shape="square")
    new_turtle.penup()
    new_turtle.color('white')
    new_turtle.goto(position)
    segments.append(new_turtle)

game_is_on = True
while game_is_on:
    screen.update()
    time.sleep(0.1)

    # for seg in segments:
    #     seg.forward(20)
        
    for seg_num in range(len(segments) -1, 0, -1):
        new_x = segments[seg_num - 1].xcor()
        new_y = segments[seg_num - 1].ycor()
        segments[seg_num].goto(new_x, new_y)
    
    segments[0].forward(20)
    segments[0].left(90)

screen.exitonclick()




# from turtle import Screen, Turtle
# import time

# screen = Screen()
# screen.setup(width=600, height=600)
# screen.bgcolor("black")
# screen.title("My Snake Game")

# screen.tracer(0)

# x_positions = [-40, -20, 0]
# segments = []

# #Create 3 turtles
# for turtle_index in range(0, 3):
#     new_turtle = Turtle(shape="square")
#     new_turtle.penup()
#     new_turtle.color('white')
#     new_turtle.goto(x=x_positions[turtle_index], y=0)
#     segments.append(new_turtle)
    



# game_is_on = True
# while game_is_on:
#     screen.update()
#     time.sleep(0.1)
#     for seg in segments:
#         seg.forward(20)
        
#     for seg_num in range(len(segments) -1, 0, -1):
#         new_x = segments[seg_num - 1].xcor()
#         new_y = segments[seg_num - 1].ycor()
#         segments[seg_num].goto(new_x, new_y)
    
#     segments[0].forward(20)
#     segments[0].left(90)

# screen.exitonclick()


