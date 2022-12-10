#!/usr/bin/env raku

my @lines = "./input".IO.lines;

constant WIN = 6;
constant DRAW = 3;
constant LOSE = 0;
constant ROCK = 1;
constant PAPER = 2;
constant SCISSORS = 3;

sub map-and-sum(&block) { @lines.map(&block).sum() }

say(map-and-sum({
    when "A X" { ROCK     + DRAW }
    when "B X" { ROCK     + LOSE }
    when "C X" { ROCK     + WIN  }
    when "A Y" { PAPER    + WIN  }
    when "B Y" { PAPER    + DRAW }
    when "C Y" { PAPER    + LOSE }
    when "A Z" { SCISSORS + LOSE }
    when "B Z" { SCISSORS + WIN  }
    when "C Z" { SCISSORS + DRAW }
}));

say(map-and-sum({
    when "B X" { ROCK     + LOSE }
    when "C X" { PAPER    + LOSE }
    when "A Y" { ROCK     + DRAW }
    when "B Y" { PAPER    + DRAW }
    when "C Y" { SCISSORS + DRAW }
    when "A Z" { PAPER    + WIN  }
    when "B Z" { SCISSORS + WIN  }
    when "C Z" { ROCK     + WIN  }
}));

