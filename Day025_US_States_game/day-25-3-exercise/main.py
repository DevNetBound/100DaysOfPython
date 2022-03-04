
import turtle

screen = turtle.Screen()
screen.title("U.S. States Game")
image = "blank_states_img.gif"
screen.addshape(image)
turtle.shape(image)

answer_state = screen.textinput(title="Guess the State", prompt="What's another state's name?").title()
# print(answer_state)

import pandas

state_names = pandas.read_csv("50_states.csv")

# print(state_names[state_names.state == f'{answer_state}'])
# choice = state_names[state_names.state == f'{answer_state}']    
# print(f'{choice.x}, {choice.y}')
# print(state_names)

# add all the values to a separate list
s_values = state_names.state.to_list()
x_values = state_names.x.to_list()
y_values = state_names.y.to_list()

l_values = {
    "name": [],
    "coordinates": [],
}
# populate the l_value dictionary 'location value'
for state_name in s_values:
    # if a state name isn't in the dictionary, add the name and coordinates
    if state_name not in l_values['name']:
        # add the name
        l_values['name'].append(state_name)
        # print(s_values.index(state_name))
        # attach index of current state to variable 'index_n'
        index_n = s_values.index(state_name)
        # all the indexes in state names match the same indexes in the x and y values
        # use index_n to apppend the proper x and y values to the dictionary
        l_values['coordinates'].append((x_values[index_n], y_values[index_n]))

# print(l_values)


def state_writer(name):
    # print(l_values['coordinates'][l_values["name"].index(name)])
    state = turtle.Turtle()
    state.ht()
    state.penup()
    state.goto(l_values['coordinates'][l_values["name"].index(name)])
    state.write(f"{name}", align="left", font=("Courier", 8, "normal"))

screen.tracer(0)
score = 0

game_on = True
while game_on:
    screen.update()
    if score != 50:
        if answer_state in s_values:
            state_writer(answer_state)
            score += 1
        elif answer_state == 'End':
            for name_states in s_values:
                state_writer(name_states)
            break
            score = 50
        else:
            pass
    elif score == 50:
        game_on = False
    answer_state = screen.textinput(title=f"Score: {score}/50", prompt="What's another state's name?").title()






































# def get_mouse_click_coor(x, y):
#     print(x, y)

# # turtle.ondrag(get_mouse_click_coor)
# turtle.onscreenclick(get_mouse_click_coor)

turtle.mainloop()


# # screen.exitonclick()

