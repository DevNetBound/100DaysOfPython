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
# while not at_goal():
#     if wall_on_right():
#         if front_is_clear():
#             move()
#         else:
#             turn_left()
#     elif right_is_clear():
#         turn_right()
#         move()
#     else:
#         turn_left()

# my own debug solution below

def turn_around():
    turn_left()
    turn_left()
    
def turn_right():
    turn_left()
    turn_left()
    turn_left()
    
turns = 0
while not at_goal():
    if int(turns) >= int(9):
        if right_is_clear():
            turn_right()
            move()
            turns+= 1
            print(turns)
        elif front_is_clear():
            move()
        else:
            turn_left()
    if int(turns) >= int(4) and int(turns) < 9:
        if front_is_clear() and right_is_clear():
            move()
        else:
            turn_left()
            turns+=1
            print(turns)
    print(turns)
    if int(turns) < int(4):
        if right_is_clear():
            turn_right()
            move()
            turns+= 1
            print(turns)
        elif front_is_clear():
            move()
        else:
            turn_left()

# my debug solution only uses one 'while' loop
# the simpler debug solution uses two 'while' loops
# If one solution doesn't work, break up the problem into parts
# and use more than one 'while' loop

# solution below from course

while front_is_clear():
    move()
turn_left()

while not at_goal():
    if right_is_clear():
        turn_right()
        move()
    elif front_is_clear():
        move()
    else:
        turn_left()

# The solution below says in the first while loop
# if nothing is in front of you keep moving forward
# once the front is not clear, turn left, 
# this places a wall to the right of the robot
# Now the next while loop comes into play.
# this loop moves the robot against the side of the wall
# towards the goal.
