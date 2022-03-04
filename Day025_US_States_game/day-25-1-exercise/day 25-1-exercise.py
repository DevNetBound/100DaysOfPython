# with open('./weather_data.csv', 'r') as csv:
#     data = csv.readlines()
#     print(data)

# import csv

# with open('./weather_data.csv', 'r') as data_file:
#     data = csv.reader(data_file)
#     temperatures = []
#     # for row in data:
#     #     print(row)
#     # for row in data:
#     #     temperatures.append(row[1])
#     # for i in range(1, len(temperatures)):
#     #     temperatures[i] = int(temperatures[i])
#     for row in data:
#         if row[1] != 'temp':
#             temperatures.append(int(row[1]))
#     print(temperatures)

import pandas

data = pandas.read_csv('weather_data.csv')
# print(type(data))
# print(data['temp'])

# data_dict = data.to_dict()
# print(data_dict)

# temp_list = data['temp'].to_list()
# print(temp_list)

# sum = 0
# for n in temp_list:
#     sum += n
#     average = sum/len(temp_list)
# print(average)

# average = sum(temp_list) / len(temp_list)
# print(average)

# print(data['temp'].mean())
# print(data['temp'].max())

# # Get Data in Columns
# print(data['condition'])
# print(data.condition)

# # Get Data in Rows
# print(data[data.day == "Monday"])
# print(data[data.temp == data.temp.max()])

# monday = data[data.day == 'Monday']
# print(monday.condition)

# monday = data[data.day == 'Monday']
# monday_temp_F = monday.temp * 9 / 5 + 32
# print(monday_temp_F)

# Create a dataframe from scratch
data_dict = {
    "students": ['Amy', 'James', 'Angela'],
    "scores": [76, 56, 65]
}

# data = pandas.DataFrame(data_dict)
# data.to_csv('new_data.csv')
