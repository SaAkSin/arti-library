<?php

function applyTwice(callable $f, int $x): int
{
    return $f($f($x));
}

echo applyTwice(fn (int $n): int => $n + 3, 1), "\n"; // 7
echo applyTwice('abs', -5), "\n";
