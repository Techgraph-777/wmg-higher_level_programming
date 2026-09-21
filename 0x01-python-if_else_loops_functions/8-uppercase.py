#!/usr/bin/python3

def uppercase(str):
    """Print a string in uppercase by converting lowercase ASCII characters."""
    result = ""
    for c in str:
        code = ord(c)
        if 97 <= code <= 122:
            result += chr(code - 32)
        else:
            result += c
    print("{}".format(result))
