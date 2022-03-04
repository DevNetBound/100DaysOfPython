import pandas

raw_data = pandas.read_csv('./2018_Central_Park_Squirrel_Census_-_Squirrel_Data.csv')

# print(data['Primary Fur Color'])

# add each value in column 'Primary Fur Color' to a list
s_count = raw_data['Primary Fur Color'].to_list()

# view the list
# print(s_count)

# s_colors = {'Gray': 0, 'Cinnamon': 0, 'Black': 0}

s_colors = {
    'colors': [],
    'total': [],
}

for color in s_count:
    if color not in s_colors['colors']:
        # add the new color as a key
        s_colors["colors"].append(color)

        # add a zero to the same index in total
        s_colors['total'].append(1)

    # elif color == 'Gray':
    #     s_colors[color] += 1
    #     pass
    # elif color == 'Cinnamon':
    #     s_colors[color] += 1
    #     pass
    # elif color == 'Black':
    #     s_colors[color] += 1
    #     pass
    else:
        s_colors['total'][s_colors['colors'].index(color)] += 1

print(s_colors)

data = pandas.DataFrame(s_colors)
data.to_csv('./squirrel_data.csv')