#!/usr/bin/python3
import random
number = random.randint(-10000, 10000)

# In Python, the modulo operator (%) with negative numbers preserves 
# the sign of the divisor, so we handle negative last digits appropriately.
last_digit = abs(number) % 10
if number < 0:
    last_digit = -last_digit

# Construct the conditional output based on the value of the last digit
if last_digit > 5:
    print(f"Last digit of {number} is {last_digit} and is greater than 5")
elif last_digit == 0:
    print(f"Last digit of {number} is {last_digit} and is 0")
else:
    print(f"Last digit of {number} is {last_digit} and is less than 6 and not 0")

