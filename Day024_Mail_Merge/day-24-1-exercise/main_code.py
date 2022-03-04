from turtle import Screen
from snake import Snake
from food import Food
from scoreboard import Scoreboard
import time

from snake import Snake

screen = Screen()
screen.setup(width=600, height=600)
screen.bgcolor("black")
screen.title("My Snake Game")
screen.tracer(0)

tim = Snake()
food = Food()
score = Scoreboard()

# points = 0
# score.score_board(points)
score.score_board()

screen.listen()
# screen listens for when directional keys are pressed, which then makes the 'tim' object move in the pressed direction.
screen.onkey(tim.up, "Up")
screen.onkey(tim.down, "Down")
screen.onkey(tim.left, "Left")
screen.onkey(tim.right, "Right")

# if I have another snake, I would used W A S D as keys to listen for.

game_is_on = True
while game_is_on:
    screen.update()
    time.sleep(0.1)

    tim.move()

    #Detect collision with food
    if tim.head.distance(food) < 15:    
        food.refresh()
        tim.extend()
        # points += 1
        # score.clear()
        score.increase_score()
    
    #Detect collision with wall
    if tim.head.xcor() > 280 or tim.head.xcor() < -280 or tim.head.ycor() > 280 or tim.head.ycor() < -280:
        # game_is_on = False
        # score.game_over()
        score.reset()
        tim.reset()

    #Detect collision with tail.
    for segment in tim.segments[1:]:
        # if segment == tim.head:
        #     pass
        #if head collides with any segment in the tail:
        if tim.head.distance(segment) < 10:
            # game_is_on = False
            #trigger game_over
            # score.game_over()
            score.reset()
            tim.reset()
        
        

screen.exitonclick()


