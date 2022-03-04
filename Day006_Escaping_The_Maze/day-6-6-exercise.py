# Reeborg's World "Maze"
def turn_around():
    turn_left()
    turn_left()
    
def turn_right():
    turn_left()
    turn_left()
    turn_left()

# Unless the robot is at empty area.
# A robot located at (x, y) = (3, 2) carries no objects.
while not at_goal():
    if wall_on_right():
        if front_is_clear():
            move()
        else:
            turn_left()
    elif right_is_clear():
        turn_right()
        move()
    else:
        turn_left()
