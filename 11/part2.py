#!/usr/bin/env python3
from pprint import pprint, pformat
import re

MONKEYS = []
DIVISOR_CAP = 1


class Monkey:
    def __init__(self, id):
        self.items = []
        self.id = id
        self.test_divisor = None
        self.op = None
        self.if_true = None
        self.if_false = None
        self.inspections = 0

    def __repr__(self):
        return f"#<Monkey {self.id}:{self.inspections} {pformat(self.items)} {self.op} IF /{self.test_divisor} THEN {self.if_true} ELSE {self.if_false}>"

    def inspect(self, item):
        self.inspections += 1
        new = item
        if self.op == "old * 19":
            new = new * 19
        elif self.op == "old + 1":
            new = new + 1
        elif self.op == "old + 8":
            new = new + 8
        elif self.op == "old * old":
            new = new * item
        elif self.op == "old + 6":
            new = new + 6
        elif self.op == "old * 17":
            new = new * 17
        elif self.op == "old + 5":
            new = new + 5
        elif self.op == "old + 3":
            new = new + 3
        new = new % DIVISOR_CAP
        return new

    def test(self, item):
        return item % self.test_divisor == 0


for line in (line.strip() for line in open("./input").readlines()):
    if line == "":
        continue

    if m := re.match(r'Monkey (\d+):', line):
        MONKEYS.append(Monkey(int(m[1])))
    elif m := re.match(r'Starting items: (.*)', line):
        MONKEYS[-1].items = [int(i.strip()) for i in m[1].split(",")]
    elif m := re.match(r'Operation: new = (.*)', line):
        MONKEYS[-1].op = m[1]
    elif m := re.match(r'Test: divisible by (\d+)', line):
        MONKEYS[-1].test_divisor = int(m[1])
        DIVISOR_CAP *= MONKEYS[-1].test_divisor
    elif m := re.match(r'If true: throw to monkey (\d+)', line):
        MONKEYS[-1].if_true = int(m[1])
    elif m := re.match(r'If false: throw to monkey (\d+)', line):
        MONKEYS[-1].if_false = int(m[1])

pprint(MONKEYS)

for round in range(10000):
    pprint(round)
    for m in MONKEYS:
        while m.items:
            i = m.items.pop(0)
            i = m.inspect(i)
            if m.test(i):
                MONKEYS[m.if_true].items.append(i)
            else:
                MONKEYS[m.if_false].items.append(i)

MONKEYS = sorted(MONKEYS, key=lambda m: m.inspections)
pprint(MONKEYS)

pprint(MONKEYS[-1].inspections * MONKEYS[-2].inspections)
