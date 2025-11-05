# Queue DS
# Flow -> First in First Out (FIFO)
from collections import deque

people = deque()

people.append("person 1")
people.append("person 2")
people.append("person 3")

print(people)

people.popleft()

print(people)