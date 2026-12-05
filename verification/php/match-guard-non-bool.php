<?php

$n = 7;
echo match (true) {
    $n % 2 => '홀수로 맞음',
    default => 'bool이 아니라 맞지 않음',
}, "\n";
