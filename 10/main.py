#!/usr/bin/env python3

ops = [line.strip().split() for line in open("./input").readlines()]

signal = []
x = 1

for op in ops:
    if op[0] == "noop":
        signal.append(x)
    if op[0] == "addx":
        signal.append(x)
        signal.append(x)
        x = x + int(op[1])

print(signal)

print(
    20 * signal[20 - 1] +
    60 * signal[60 - 1] +
    100 * signal[100 - 1] +
    140 * signal[140 - 1] +
    180 * signal[180 - 1] +
    220 * signal[220 - 1]
)

row = 0
col = 0

for sprite in signal:
    if sprite - 1 == col or sprite == col or sprite + 1 == col:
        print("#", end="")
    else:
        print(".", end="")
    col += 1
    if col == 40:
        col = 0
        print("")
