# Human
# Primate -> dna, fear, -> Inherit

# parent
class Human:
    def eat(self):
        print('eat')

    def sleep(self):
        print('sleep')


class Person(Human):
    def play_game(self):
        print('play game')

aungmyatmoe = Person()
aungmyatmoe.eat()
aungmyatmoe.play_game()
aungmyatmoe.sleep()