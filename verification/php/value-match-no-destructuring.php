<?php

$x = 9;
$pair = [1, 2];
echo match ($pair) {
    [$x, 2] => '분해해 $x에 담음',
    [1, 2] => '배열 값끼리 비교',
    default => '맞지 않음',
}, "\n";
echo $x, "\n";
