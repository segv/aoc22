#!/usr/bin/env raku

my @chars = "./input".IO.lines.map({ $_.split("").Slip }).grep( { m/ \w+ / } );

my $width = 14;

for $width..@chars.elems -> $i {
    if (bag | @chars[$i - $width .. $i - 1]).values.elems == $width {
       say $i;
       exit(0);
    }
}

say "Not found.";
