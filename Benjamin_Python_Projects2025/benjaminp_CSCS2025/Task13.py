import random

class Brain:
     None

class Eye:
     None
    

class Thing:
    color = ("red", "white", "blue", "silver")

Thing.color = random.choice(Thing.color)

if Thing.color == "red":
    print("The thing is red")
elif Thing.color == "white":
    print("The thing is white")
elif Thing.color == "blue":
    print("The thing is blue")
elif Thing.color == "silver":
    print("The thing is silver")


