#!/usr/bin/python3
import random
number = random.randint(-10000, 10000)
a=number%10
if a > 5:
    print("{} and is greater than 5".format(a))
elif a < 6:
    print("{} and is less than 6 and not 0".format(a))
else:
    print("{} and is 0".format(a))