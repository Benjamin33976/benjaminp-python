import LcgTest
import random

hat = LcgTest.Lcg()
winning = []

for _ in range(5):
    winning.append (round (hat.next(1, 50) ))
    print("Winning numbers are: ", winning)