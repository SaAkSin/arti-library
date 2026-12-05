<?php

$rate = 10;
$withTax = fn (int $price): int => $price + intdiv($price * $rate, 100);
$rate = 20;
echo $withTax(1000), "\n";

$count = 0;
$increment = fn () => $count++;
$increment();
$increment();
echo $count, "\n";
