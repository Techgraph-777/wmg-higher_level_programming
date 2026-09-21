#!/usr/bin/python3

# Print all unique two-digit combinations in ascending order 
# where the first digit is strictly less than the second digit.
for i in range(10):
    for j in range(i + 1, 10):
        if i == 8 and j == 9:
            print("{}{}".format(i, j))
        else:
            print("{}{}, ".format(i, j), end="")
