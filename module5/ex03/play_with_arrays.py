#!/usr/bin/env python3

numbers = [2, 8, 9, 48, 8, 22, -12, 2]

modified = []

for number in numbers:
    if number > 5:
        modified.append(number + 2)
unique = set(modified)
print(numbers)
print(modified)
print(unique)