#!/usr/bin/env python3
# flake8: noqa
import sys
from pprint import pprint
steps = [line.strip().split() for line in open("./input").readlines()]

hx, hy = 0, 0
tx, ty = 0, 0


MOVES = [
#        -2        -1         0        +1        +2
    [ (-1, +1), (-1, +1), ( 0, +1), (+1, +1), (+1, +1) ], # +2
    [ (-1, +1), ( 0,  0), ( 0,  0), ( 0,  0), (+1, +1) ], # +1
    [ (-1,  0), ( 0,  0), ( 0,  0), ( 0,  0), (+1,  0) ], #  0
    [ (-1, -1), ( 0,  0), ( 0,  0), ( 0,  0), (+1, -1) ], # -1
    [ (-1, -1), (-1, -1), ( 0, -1), (+1, -1), (+1, -1) ], # -2
]
MOVES = list(reversed(MOVES))

def follow(hx, hy, tx, ty):
    # print(f"H@({hx:02}, {hy:02}) T@({tx:02}, {ty:02})")

    dx = hx - tx
    dy = hy - ty
    # print(f"D: ({dy:02}, {dy:02})")

    assert -2 <= dx <= 2
    assert -2 <= dy <= 2

    mx = MOVES[dy + 2][dx + 2][0]
    my = MOVES[dy + 2][dx + 2][1]

    # print(f"Move: ({mx:02}, {my:02})")

    return (tx + mx, ty + my)


seen = set()

LEN = 10

ROPE = [[0,0] for _ in range(LEN)]

for direction, distance in steps:
    distance = int(distance)
    for _ in range(distance):
        print(f"-- {direction} {_ + 1}/{distance}")
        if direction == "U":
            ROPE[0][1] += +1
        elif direction == "D":
            ROPE[0][1] += -1
        elif direction == "L":
            ROPE[0][0] += -1
        elif direction == "R":
            ROPE[0][0] += +1

        for i in range(LEN - 1):
            x, y = follow(ROPE[i][0], ROPE[i][1], ROPE[i + 1][0], ROPE[i + 1][1])
            ROPE[i + 1][0] = x
            ROPE[i + 1][1] = y

        seen.add((ROPE[LEN - 1][0], ROPE[LEN - 1][1]))


print(len(seen))
