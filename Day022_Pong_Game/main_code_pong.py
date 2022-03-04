from turtle import Screen
from paddle import Paddle

screen = Screen()

screen.setup(width=800, height=600)
screen.bgcolor("black")
screen.title("Pong")

#### BACKGROUND IS ABOVE ####
screen.tracer(0)

##########
from ball import Ball

ball = Ball()


import time
##########

from scoreboard import Scoreboard
scoreboard = Scoreboard()


# tracer turns off animation
screen.tracer(0)

left_p = Paddle((-350, 0))
right_p = Paddle((350, 0))

screen.listen()
screen.onkeypress(right_p.go_up, "Up")
screen.onkeypress(right_p.go_down, "Down")
screen.onkeypress(left_p.go_up, "w")
screen.onkeypress(left_p.go_down, "s")

game_on = True

while game_on:
    time.sleep(ball.move_speed)
    screen.update()
    ball.move()

    #Detect collision with wall
    if ball.ycor() > 280 or ball.ycor() < -280:
        #needs to bounce
        ball.bounce_y()

    #Detect collision with paddle
    if ball.distance(right_p) < 50 and ball.xcor() > 320 or ball.distance(left_p) < 50 and ball.xcor() < -320:
        ball.bounce_x()
    
    #Detect R paddle misses
    if ball.xcor() > 380:
        ball.reset_position()
        scoreboard.l_point()

    #Detect L paddle misses
    if ball.xcor() < -380:
        ball.reset_position()
        scoreboard.r_point()

#### BACKGROUND BELOW ABOVE ####

screen.exitonclick()
