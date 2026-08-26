#!/usr/bin/env python3

table = 0
multiplier = 0

while table <= 10:
    print("Table of", table, end=": ")

    while multiplier <= 10:
        print(table * multiplier, end=" ")
        multiplier = multiplier + 1

    print()
    multiplier = 0
    table = table + 1