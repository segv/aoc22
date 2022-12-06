#!/usr/bin/env python3
from pprint import pprint

lines = (line.strip() for line in open("./input").readlines())

elves = [0]

for line in lines:
    if line == "":
        elves.append(0)
    else:
        elves[-1] += int(line)

most = max(enumerate(elves), key=lambda i: i[1])
pprint(most)

elves = sorted(elves)
pprint(elves[-1] + elves[-2] + elves[-3])
