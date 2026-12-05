<?php

function apply(int $n, Closure $f = static function (int $x): int {
    return $x * 2;
}): int
{
    return $f($n);
}

echo apply(5), "\n";
