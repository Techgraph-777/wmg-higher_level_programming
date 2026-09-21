#!/usr/bin/python3

# Print numbers from 0 to 99 formatted with two digits (leading zeros),
# separated by a comma and a space, ending with a newline.
for i in range(100):
    if i == 99:
        print("{:02d}".format(i))
    else:
        print("{:02d}, ".format(i), end="")
