# ascending, descending

numbers = [2, 1, 3, 4, 5, 6, 7, 8, 9, 10]

print("Original: ", numbers)

numbers.sort()

print("Ascending: ", numbers)

numbers.sort(reverse=True)

print("Descending: ", numbers)

# org
num_list = [30, 10, 20, 40, 50]
num_list_copy = sorted(num_list, reverse=True)

print(num_list)
print(num_list_copy)
