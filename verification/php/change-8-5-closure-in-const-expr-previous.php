<?php

function apply(int $n, ?Closure $f = null): int
{
    $f ??= static fn (int $x): int => $x * 2;
    return $f($n);
}

echo apply(5), "\n";
