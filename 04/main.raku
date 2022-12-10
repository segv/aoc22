#!/usr/bin/env raku

my $p1 = 0;
my $p2 = 0;

for "./input".IO.lines -> $line {
    if $line ~~ / (\d+) "-" (\d+) "," (\d+) "-" (\d+) / {
       my $a = ($0 .. $1).list;
       my $b = ($2 .. $3).list;
       my $overlap = $a (&) $b;
       if $overlap.elems == $a.elems or $overlap.elems == $b.elems {
          $p1 += 1;
       }
       if $overlap.elems > 0 {
          $p2 += 1
       }
    }
}

say $p1;
say $p2;
