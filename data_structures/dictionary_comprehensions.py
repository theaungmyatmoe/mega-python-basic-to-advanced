dict = {x: x * x for x in [1, 2, 3]}
# x: x*x
# key:  value
print(dict)

students = {
    "Alice": 50,
    "Bob": 60,
    "Charlie": 40,
}

result = {
    key: "Pass" if value >= 50 else "Failed" for key, value in students.items()
}

print("Result: ", result)