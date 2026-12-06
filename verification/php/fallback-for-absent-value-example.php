<?php

function reserveValue(): string
{
    echo '대체', PHP_EOL;
    return '미정';
}

$entry = ['count' => 0, 'label' => '', 'ready' => false, 'date' => null];
foreach (['count', 'label', 'ready', 'date', 'route'] as $key) {
    var_export($entry[$key] ?? reserveValue());
    echo PHP_EOL;
}
