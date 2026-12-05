<?php

$rate = 10;
$withTax = function (int $price) use ($rate): int {
    return $price + intdiv($price * $rate, 100);
};
$rate = 20;
echo $withTax(1000), "\n"; // 1100
