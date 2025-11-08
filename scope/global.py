# Top Level Script
# Global Scope
name = "Aung Myat Moe"

# Local Scope
def greet():
    age = 22
    # Shadow
    name = "Su Thitsar"

    print("Hello ", name)
    print("My age is ", age)

greet()