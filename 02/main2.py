#!/usr/bin/env python3
rounds = [line.strip() for line in open("./input").readlines()]

points = dict(
    win=6,
    draw=3,
    lose=0,
    rock=1,
    paper=2,
    scissors=3,
)

# A for Rock, B for Paper, and C for Scissors
# X for Rock, Y for Paper, and Z for Scissors
lookup = {
    "A X": points["rock"]     + points["draw"],
    "B X": points["rock"]     + points["lose"],
    "C X": points["rock"]     + points["win"],
    "A Y": points["paper"]    + points["win"],
    "B Y": points["paper"]    + points["draw"],
    "C Y": points["paper"]    + points["lose"],
    "A Z": points["scissors"] + points["lose"],
    "B Z": points["scissors"] + points["win"],
    "C Z": points["scissors"] + points["draw"],
}

print(sum([lookup[line] for line in rounds]))

# A for Rock, B for Paper, and C for Scissors
# X means you need to lose, Y means you need to end the round in a
# draw, and Z means you need to win. Good luck!"
lookup = {
    "A X": points["scissors"] + points["lose"],
    "B X": points["rock"]     + points["lose"],
    "C X": points["paper"]    + points["lose"],
    "A Y": points["rock"]     + points["draw"],
    "B Y": points["paper"]    + points["draw"],
    "C Y": points["scissors"] + points["draw"],
    "A Z": points["paper"]    + points["win"],
    "B Z": points["scissors"] + points["win"],
    "C Z": points["rock"]     + points["win"],
}

print(sum([lookup[line] for line in rounds]))
