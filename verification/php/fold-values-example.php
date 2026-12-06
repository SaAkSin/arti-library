<?php

$addCharge = static fn(int $balance, int $charge): int => $balance + $charge;
echo array_reduce([4, 3, 2], $addCharge, 10), ':',
    array_reduce([], $addCharge, 10);
