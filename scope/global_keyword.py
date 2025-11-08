count = 0

def increment():
    # Ownership
    global count

    count += 1

    # read -> access
    # modify
    print("Inner Count", count)


print("Before Increment: ", count)
increment()
print("After Increment: ", count)