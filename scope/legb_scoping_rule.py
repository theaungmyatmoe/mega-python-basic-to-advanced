# Scope Precedence Rules (LEGB)
# Python searches for a variable in this order:
# Local: Inside the current function.
#
# Enclosing: In the scopes of any enclosing functions.
#
# Global: At the top level of the module.
#
# Built-in: In the Python built-in names.


# Global
name = "Aung Myat Moe"

# Local
def outer():
    age = 22

    # Enclosing
    def inner():
        print("Inner function age: ", age)
        print("Inner Function")

    print("Outer function age: ", age)
    print("Outer Function")
    inner()

print(name)
outer()