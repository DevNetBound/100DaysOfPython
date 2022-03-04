with open("file1.txt", 'r') as file:
    file_1 = file.readlines()
    # file_1 = [num.strip('\n') for num in file_1 if num]
    # print(file_1)

with open("file2.txt", 'r') as file:
    file_2 = file.readlines()
    # file_2 = [num.strip('\n') for num in file_2 if num]
    # print(file_2)

result = [int(num) for num in file_1 if num in file_2]


# Write your code above 👆


print(result)


