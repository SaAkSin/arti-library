<?php

$withTax = function (int $price) use ($rate): int {
    return $price + intdiv($price * $rate, 100);
};
