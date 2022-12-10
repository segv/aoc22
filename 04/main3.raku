#!/usr/bin/env raku

my @rucksacks =
   "./input"
   .IO
   .lines
   .map({ m/ (\d+) "-" (\d+) "," (\d+) "-" (\d+) / })
   .grep({ $_ })
   .map({ [ ($_[0] .. $_[1]).Set, ($_[2] .. $_[3]).Set ] });

my $p1 = @rucksacks.grep({ $_[0] (>=) $_[1] or $_[0] (<=) $_[1] }).elems;
my $p2 = @rucksacks.grep({ $_[0] (&) $_[1] }).elems;

say $p1;
say $p2;
