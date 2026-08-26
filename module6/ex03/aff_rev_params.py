#!/usr/bin/env python3

import sys

if len(sys.argv) > 1:
    for argument in sys.argv[1:][::-1]:
        print(argument)
else:
    print("none")