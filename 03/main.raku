#!/usr/bin/env raku

for "./input".IO.lines -> $line {
    say $line.split("").join("");
    my @left = $line.split("")[0 .. */2 - 1];
    say @left.join("");
    my @right = $line.split("")[*/2 .. *];
    say @right.join("");

    my $shared = set(@left) (&) set(@right);
    say $shared;
    say $shared.keys[0];
    # say "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ".index($shared.keys[0])
}
