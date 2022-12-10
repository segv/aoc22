#!/usr/bin/env raku

my @lines = "./input".IO.lines;
my @stack_layout = @lines.grep(/ "[" /);
my @movements = @lines.grep(/ "move" /);

my %stacks = %();

for @stack_layout.map({ m/ ^ .(.).  [ " " .(.). ]+ $ / }) {
    # my $match = m/ ^ .(.).  [ " " .(.). ]+ $ /;
    my @columns = [ $_[0] ].append( $_[1] );
    for @columns.kv -> $count, $crate {
        my $stack = $count + 1;
        unless %stacks{$stack}:exists {
             %stacks{$stack} = [ ];
        }
        if $crate ne " " {
            %stacks{$stack}.unshift($crate);
        }
    }
}

say %stacks;

for @movements.map({ m/ ^ "move " ( \d+ ) " from " ( \d+ ) " to " (\d+) $ / }) {
    say %stacks;
    my ($count, $src, $dst) = @$_;
    say "Will move {$count} from {$src} to {$dst}";
    %stacks{$dst}.push(| %stacks{$src}[* - $count .. * - 1]);
    %stacks{$src} = [ %stacks{$src}[0 .. * - $count - 1] ];
    # for 1 .. $count {
    #     %stacks{$dst}.push(%stacks{$src}.pop);
    # }
}

say %stacks;

# say %stacks.keys.sort.map({ %stacks{$_}[*-1] }).join("");
say %stacks.sort(*.key)>>.kv.map( *[1][*-1] ).join("");

