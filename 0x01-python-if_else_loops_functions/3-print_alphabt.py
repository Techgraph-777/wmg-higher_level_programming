#!/usr/bin/python3

# Print the lowercase alphabet except for 'q' and 'e' 
# using ASCII values inside a single loop with string formatting.
for i in range(97, 123):
    if chr(i) != 'e' and chr(i) != 'q':
        print("{}".format(chr(i)), end="")
