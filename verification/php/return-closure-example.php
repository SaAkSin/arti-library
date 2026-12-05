<?php

function multiplier(int $factor): Closure
{
    return fn (int $x): int => $x * $factor;
}

$triple = multiplier(3);
echo $triple(5), "\n"; // 15
