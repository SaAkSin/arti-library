<?php

declare(strict_types=1);

function acceptReady(true $ready): true
{
    return $ready;
}

var_export(acceptReady(true));
echo PHP_EOL;

acceptReady(false);
