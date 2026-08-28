#!/usr/bin/env python3
import sys

if len(sys.argv) != 2:
    print("none")
else:
    found = False
    for character in sys.argv[1]:
        if character == "z":
            print(character, end="")
            found = True
    if found == False:
        print("none")