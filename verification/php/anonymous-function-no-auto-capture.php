<?php

$base = 10;
$add = function (int $x): int {
    return $x + (int) $base;
};
echo $add(1), "\n";
