<?php

function generatedLabels(array $desks, &$calls)
{
    foreach ($desks as $desk) {
        ++$calls;
        yield 'D' . $desk;
    }
}

$calls = 0;
$labels = generatedLabels([4, 6, 8], $calls);
echo $calls, ':';
echo $labels->current(), ':', $calls, ':';
$labels->next();
echo $labels->current(), ':', $calls, ':';
$labels->current();
echo $calls;
