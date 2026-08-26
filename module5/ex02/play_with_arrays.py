#!/usr/bin/env python3

numbers = [2, 4, 6, 8, 10, -2, -4]

modified = []

for number in numbers:
    if number > 5:
        modified.append(number + 2)
print(numbers)
print(modified) 