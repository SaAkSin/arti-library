<?php

function scanLabel(): bool
{
    echo '스캔', PHP_EOL;
    return true;
}

$available = false;
var_export($available && scanLabel());
echo PHP_EOL;
var_export(!$available || scanLabel());
echo PHP_EOL;
var_export($available || scanLabel());
