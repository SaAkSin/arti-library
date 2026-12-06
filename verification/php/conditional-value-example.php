<?php

function label(string $state): string
{
    echo $state, PHP_EOL;
    return $state;
}

$available = true;
echo '[' . ($available ? label('준비') : label('대기')) . ']';
