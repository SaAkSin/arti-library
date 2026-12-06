<?php

function labels()
{
    $slot = 4;
    yield 'D' . $slot;
    $slot += 3;
    yield 'D' . $slot;
}

$labels = labels();
echo $labels->current(), ':', $labels->current(), ':';
$labels->next();
echo $labels->current(), ':';
$labels->next();
echo $labels->valid() ? '열림' : '끝';
