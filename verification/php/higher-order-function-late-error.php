<?php

function applyTwice(callable $f, int $x): int
{
    return $f($f($x));
}

echo "넘길 때는 오류 없음\n";
echo applyTwice(fn (string $s): string => $s . '!', 1), "\n";
