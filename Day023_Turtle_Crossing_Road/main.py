import time
from turtle import Screen
from player import Player
from car_manager import CarManager
from scoreboard import Scoreboard

screen = Screen()
screen.setup(width=600, height=600)
screen.tracer(0)

tt = Player()
score = Scoreboard()
tim = CarManager()

screen.listen()
screen.onkeypress(tt.up, "Up")

game_is_on = True
while game_is_on:
    
    time.sleep(0.1)
    screen.update()

    #Detect successful crossing with finish line
    if tt.is_at_finish_line():
        tt.go_to_start()
        tim.level_up()
        score.increase_level()
        pass

    tim.create_cars()
    tim.move_cars()

    #Detect collision with car
    for car in tim.all_cars:
        if car.distance(tt) < 20:
            game_is_on = False
            score.game_over()

screen.exitonclick()
