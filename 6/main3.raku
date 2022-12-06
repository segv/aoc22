#!/usr/bin/env raku

my @chars = "./input".IO.lines.map({ $_.split("").Slip }).grep( { m/ \w+ / } );

for 4, 14 -> $width {
    for $width..@chars.elems -> $i {
        if @chars[$i - $width .. $i - 1].Set.elems == $width {
           say $i;
           last;
        }
    }
}

