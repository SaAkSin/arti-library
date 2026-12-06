<?php

function hasReadingShape(array $entry): bool
{
    return array_is_list($entry) && count($entry) === 2
        && is_string($entry[0]) && is_int($entry[1]);
}

$reading = ['north', 5];
echo $reading[0], ' ', $reading[1], "\n";
var_dump(hasReadingShape($reading), hasReadingShape([5, 'north']));
