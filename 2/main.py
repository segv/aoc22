#!/usr/bin/env python3
rounds = []
for line in open("./input").readlines():
    left, right = line.strip().split()
    if left == "A":
        rounds.append(["rock", right])
    elif left == "B":
        rounds.append(["paper", right])
    elif left == "C":
        rounds.append(["scissors", right])

points = dict(
    win=6,
    draw=3,
    lose=0,
    rock=1,
    paper=2,
    scissors=3,
)

################################
score = 0
for them, us in rounds:

    # A for Rock, B for Paper, and C for Scissors
    # X for Rock, Y for Paper, and Z for Scissors
    if us == "X":
        score += points["rock"]
        if them == "rock":
            score += points["draw"]
        if them == "scissors":
            score += points["win"]
    if us == "Y":
        score += points["paper"]
        if them == "paper":
            score += points["draw"]
        if them == "rock":
            score += points["win"]
    if us == "Z":
        score += points["scissors"]
        if them == "scissors":
            score += points["draw"]
        if them == "paper":
            score += points["win"]

print(score)

################################
score = 0
for them, us in rounds:

    # X means you need to lose, Y means you need to end the round in a
    # draw, and Z means you need to win. Good luck!"

    if us == "X":  # lose
        score += points["lose"]
        if them == "rock":
            score += points["scissors"]
        if them == "paper":
            score += points["rock"]
        if them == "scissors":
            score += points["paper"]
    if us == "Y":  # draw
        score += points["draw"]
        if them == "rock":
            score += points["rock"]
        if them == "paper":
            score += points["paper"]
        if them == "scissors":
            score += points["scissors"]
    if us == "Z":  # win
        score += points["win"]
        if them == "rock":
            score += points["paper"]
        if them == "paper":
            score += points["scissors"]
        if them == "scissors":
            score += points["rock"]

print(score)
