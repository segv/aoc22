#!/usr/bin/env python3
from pprint import pprint, pformat
import re


class Rules:
    def __init__(self):
        self.monkeys = []
        self.divisor_cap = 1

    def load(self):
        for line in (line.strip() for line in open("./input").readlines()):
            if line == "":
                continue

            if m := re.match(r'Monkey (\d+):', line):
                self.monkeys.append(Monkey(int(m[1])))
            elif m := re.match(r'Starting items: (.*)', line):
                self.monkeys[-1].items = [int(i.strip()) for i in m[1].split(",")]
            elif m := re.match(r'Operation: new = (.*)', line):
                self.monkeys[-1].op = m[1]
            elif m := re.match(r'Test: divisible by (\d+)', line):
                self.monkeys[-1].test_divisor = int(m[1])
                self.divisor_cap *= self.monkeys[-1].test_divisor
            elif m := re.match(r'If true: throw to monkey (\d+)', line):
                self.monkeys[-1].if_true = int(m[1])
            elif m := re.match(r'If false: throw to monkey (\d+)', line):
                self.monkeys[-1].if_false = int(m[1])
        return self

    def update_worry_level(self, monkey, item):
        return self.reduce_worry_level(monkey.inspect(item))

    def play(self):
        for round in range(self.rounds):
            # pprint(round)
            for m in self.monkeys:
                while m.items:
                    i = m.items.pop(0)
                    i = m.inspect(i)
                    i = self.reduce_worry_level(i)
                    if m.test(i):
                        self.monkeys[m.if_true].items.append(i)
                    else:
                        self.monkeys[m.if_false].items.append(i)

    def monkey_business(self):
        monkeys = sorted(self.monkeys, key=lambda m: m.inspections)
        return monkeys[-1].inspections * monkeys[-2].inspections


class RulesPart1(Rules):
    rounds = 20

    def reduce_worry_level(self, worry_level):
        return int(worry_level / 3)


class RulesPart2(Rules):
    rounds = 10000

    def reduce_worry_level(self, worry_level):
        return worry_level % self.divisor_cap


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
        if self.op == "old * 19":
            return item * 19
        elif self.op == "old + 1":
            return item + 1
        elif self.op == "old + 8":
            return item + 8
        elif self.op == "old * old":
            return item * item
        elif self.op == "old + 6":
            return item + 6
        elif self.op == "old * 17":
            return item * 17
        elif self.op == "old + 5":
            return item + 5
        elif self.op == "old + 3":
            return item + 3

    def test(self, item):
        return item % self.test_divisor == 0


################################
part1 = RulesPart1().load()
part1.play()
pprint(part1.monkey_business())


################################
part2 = RulesPart2().load()
part2.play()
pprint(part2.monkey_business())
