# List Unpacking
list1 = [1, 2, 3]
list2 = [3, 5, 6]

list3 = [*list1, *list2]

print(list3)

# Dictionary Unpacking

name_dict1 = {'a': 'apple', 'b': 'banana'}
name_dict2 = {'b': 'mango', 'd': 'pineapple'}

# if same key -> override by second dic key
new_dic = {**name_dict1, **name_dict2}

print(new_dic)
