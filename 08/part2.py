#!/usr/bin/env python3
from pprint import pprint  # noqa: F401
import sys
import logging

logging.basicConfig(level=logging.DEBUG)
log = logging.getLogger(__name__)

grid = [[int(x) for x in line.strip()] for line in open("./input").readlines()]

SIZE = 99


def scenic_score(row, col):
    my_height = grid[row][col]

    north = 0
    for x in [x - 1 for x in range(row, 0, -1)]:
        north += 1
        if grid[x][col] >= my_height:
            break
    log.debug(str(north))

    south = 0
    for x in [x for x in range(row + 1, SIZE)]:
        south += 1
        if grid[x][col] >= my_height:
            break
    log.debug(str(south))

    east = 0
    for x in [x for x in range(col + 1, SIZE)]:
        east += 1
        if grid[row][x] >= my_height:
            break
    log.debug(str(east))

    west = 0
    for x in [x - 1 for x in range(col, 0, -1)]:
        west += 1
        if grid[row][x] >= my_height:
            break
    log.debug(str(west))

    return north * south * east * west

# pprint(grid[1][2])
# pprint(is_visible(1, 2))

# scenic_score(0, 13)
# sys.exit(0)

max_scenic_score = 0
for row in range(SIZE):
    for col in range(SIZE):
        max_scenic_score = max(max_scenic_score, scenic_score(row, col))

pprint(max_scenic_score)
