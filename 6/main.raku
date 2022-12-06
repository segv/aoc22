#!/usr/bin/env raku

my @chars = "./input".IO.lines.map({ $_.split("").Slip }).grep( { m/ \w+ / } );

my $width = 14;

for $width..@chars.elems -> $i {
    say $i ~ ": " ~ @chars[$i - $width .. $i - 1];
    
    my %h is default(0) = %();
    for 1..$width {
        %h{@chars[$i - $_]} += 1;
    }

   if 1 == %h.values.all {
      say $i;
      exit(0);
   }
}

say "Not found.";
