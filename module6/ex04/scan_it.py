#!/usr/bin/env python3

import sys

if len(sys.argv) ==3:
    if sys.argv[1] in sys.argv[2]:
        print (sys.argv[2].count(sys.argv[1]))
    else:
        print("none")

else:
    print("none")
