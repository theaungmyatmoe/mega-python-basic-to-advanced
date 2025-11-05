# type
# list -> scalar type
# array -> typed -> same type collection

from array import array

number_list = [1, 2, 3, 4, 5, 6]

array_number_list = array('i', [1,2,3,4,5,6]) # integer array
array_number_list.append(3.14) # cannot add
print(array_number_list)