#!/usr/bin/env python3
import sys

if len(sys.argv[1:]) == 0:
    print("none")
else:
    for word in sys.argv[1:]:
        if word.find("ism") == len(word) - 3:
            pass
        else:
            print(word + "ism")