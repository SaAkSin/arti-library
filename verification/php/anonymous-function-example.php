<?php

$double = function (int $x): int {
    return $x * 2;
};
$triple = fn (int $x): int => $x * 3;
echo $double(4) + $triple(1), "\n"; // 11
