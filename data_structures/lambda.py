number_list = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

filtered_list = filter(lambda x: x % 2 == 0, number_list)

print(list(filtered_list))
