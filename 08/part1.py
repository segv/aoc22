#!/usr/bin/env python3
from pprint import pprint  # noqa: F401

grid = [[int(x) for x in line.strip()] for line in open("./input").readlines()]

SIZE = 99


def is_visible(row, col):
    my_height = grid[row][col]
    north = True
    for a in range(0, row):
        if grid[a][col] >= my_height:
            north = False

    south = True
    for i in range(row + 1, SIZE):
        if grid[i][col] >= my_height:
            south = False

    west = True
    for i in range(0, col):
        if grid[row][i] >= my_height:
            west = False

    east = True
    for i in range(col + 1, SIZE):
        if grid[row][i] >= my_height:
            east = False

    return north or south or east or west

# pprint(grid[1][2])
# pprint(is_visible(1, 2))

num_visibile = 0
for row in range(SIZE):
    for col in range(SIZE):
        if is_visible(row, col):
            num_visibile += 1

pprint(num_visibile)
