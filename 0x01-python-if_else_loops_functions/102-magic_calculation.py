#!/usr/bin/python3

def magic_calculation(a, b, c):
    """Match the exact bytecode behavior provided in the prompt."""
    if a < b:
        return c
    elif c > b:
        return a + b
    else:
        return (a * b) - c
