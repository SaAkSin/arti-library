<?php

$value = -12.75;
echo (int) $value, ' ', round($value), "\n";

foreach (array(-128, 127, 128) as $number) {
    echo $number < -128 || $number > 127 ? "out-of-range\n" : "accepted\n";
}
