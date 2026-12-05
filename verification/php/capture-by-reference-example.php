<?php

$count = 0;
$increment = function () use (&$count): void {
    $count++;
};
$increment();
$increment();
echo $count, "\n"; // 2
