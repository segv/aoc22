#!/usr/bin/env python3
from pprint import pprint

text = open("./input").read()
elves = text.split("\n\n")
elves = (elf.split() for elf in elves)
calories = enumerate(sum(int(cal) for cal in elf) for elf in elves)
calories = sorted(calories, key=lambda c: c[1])

pprint(calories[-1])
pprint(calories[-1][1] + calories[-2][1] + calories[-3][1])
