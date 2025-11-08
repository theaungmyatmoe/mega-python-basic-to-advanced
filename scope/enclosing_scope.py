# Mother
def outer():
    x = 10

    # Child
    def inner():
        x = 20 # shadowing
        print("Outer x from INNER function: ", x)
        print("Inner Function")


    print("Outer Function")
    print("Outer X: ", x) # outer function variable
    inner()

outer()