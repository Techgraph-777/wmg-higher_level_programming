#!/usr/bin/python3

# Iterate through ASCII values from 'a' (97) to 'z' (122) 
# and print them continuously on a single line without a newline.
for i in range(97, 123):
    print("{}".format(chr(i)), end="")
