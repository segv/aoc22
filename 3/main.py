#!/usr/bin/env python3
from pprint import pprint  # noqa: F401
lines = [line.strip() for line in open("./input")]

s1 = 0
for line in lines:
    mid = int(len(line) / 2)
    left = set(line[:mid])
    right = set(line[mid:])
    # pprint(left)
    # pprint(right)
    common = (left & right).pop()
    # pprint(common)
    prio = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ".find(common) + 1
    # pprint(prio)
    s1 += prio

print(s1)

s2 = 0
while lines:
    a = set(lines.pop(0))
    b = set(lines.pop(0))
    c = set(lines.pop(0))
    # pprint([a,b,c])
    common = (a & b & c).pop()
    # pprint(common)
    prio = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ".find(common) + 1
    # pprint(prio)
    s2 += prio

print(s2)
