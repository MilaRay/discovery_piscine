#!/usr/bin/env python3

import sys

def shrink(item):
        print(item[0:8])

def enlarge(item):
    while  len(item) < 8:
        item =  item + 'Z'
    print(item)


for element in sys.argv[1:]:
    if len(element) == 8:
        print(element)
    elif len(element) > 8:
        shrink(element)       
    elif len(element) < 8: 
        enlarge(element)
