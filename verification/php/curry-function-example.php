<?php

function totalCost(int $price, int $quantity, int $delivery): int
{
    return $price * $quantity + $delivery;
}

$curried = static fn(int $price): Closure =>
    static fn(int $quantity): Closure =>
        static fn(int $delivery): int => totalCost($price, $quantity, $delivery);
$quantityForFive = $curried(5);
echo $quantityForFive(3)(2), ':', $quantityForFive(4)(2);
