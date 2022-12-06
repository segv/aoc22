#!/usr/bin/env perl
use v5.34;
use experimental qw(switch);
use File::Slurp  qw(read_file);
use List::Util   qw(sum);

use constant WIN => 6;
use constant DRAW => 3;
use constant LOSE => 0;
use constant ROCK => 1;
use constant PAPER => 2;
use constant SCISSORS => 3;

my @lines = read_file("input", chomp=>1);

# A for Rock, B for Paper, and C for Scissors
# X for Rock, Y for Paper, and Z for Scissors
my @points = map {
  given ($_) {
    when ("A X") { ROCK     + DRAW }
    when ("B X") { ROCK     + LOSE }
    when ("C X") { ROCK     + WIN  }
    when ("A Y") { PAPER    + WIN  }
    when ("B Y") { PAPER    + DRAW }
    when ("C Y") { PAPER    + LOSE }
    when ("A Z") { SCISSORS + LOSE }
    when ("B Z") { SCISSORS + WIN  }
    when ("C Z") { SCISSORS + DRAW }
  }
} @lines;
say sum @points;

# X means you need to lose, Y means you need to end the round in a
# draw, and Z means you need to win.
my @points = map {
  given ($_) {
    when ("A X") { SCISSORS + LOSE }
    when ("B X") { ROCK     + LOSE }
    when ("C X") { PAPER    + LOSE }
    when ("A Y") { ROCK     + DRAW }
    when ("B Y") { PAPER    + DRAW }
    when ("C Y") { SCISSORS + DRAW }
    when ("A Z") { PAPER    + WIN  }
    when ("B Z") { SCISSORS + WIN  }
    when ("C Z") { ROCK     + WIN  }
  }
} @lines;
say sum @points;
