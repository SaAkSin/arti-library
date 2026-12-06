<?php

$queue = [3 => 'start', 7 => (object) ['count' => 4], 12 => 'end'];
$window = array_slice($queue, 1, 1);
$window[0]->count = 6;
$window[] = 'next';

echo $queue[7]->count, ' ', count($queue), ' ', count($window), "\n";
echo implode(',', array_keys(array_slice($queue, 1, 1, true))), "\n";
echo count(array_slice($queue, 20)), "\n";
