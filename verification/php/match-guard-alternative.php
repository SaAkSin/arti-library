<?php

foreach ([-3, 0, 4, 7] as $n) {
$label = match (true) {
    $n < 0 => '음수',
    $n === 0 => '영',
    $n % 2 === 0 => '양의 짝수',
    default => '양의 홀수',
};
    echo $label, "\n";
}
