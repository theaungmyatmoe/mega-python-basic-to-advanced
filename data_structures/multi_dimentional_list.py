number_matrix_list = [
    [1, 2, 3],  # row 0
    [4, 5, 6],  # row 1
    [7, 8, 9]  # row 2
]

# Double Looping
for key, row in enumerate(number_matrix_list):
    print("row no => ", key)
    print("row => ", row)
    for col in row:
        print("col => ", col)
