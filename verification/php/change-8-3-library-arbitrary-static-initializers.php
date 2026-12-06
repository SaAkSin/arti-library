<?php

function openingAmount(int $n): int
{
    static $initial = $n + 4;
    return $initial;
}
echo openingAmount(5), ',', openingAmount(8);
