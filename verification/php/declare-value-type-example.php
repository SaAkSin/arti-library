<?php

declare(strict_types=1);

class MeterReading
{
    public int $units = 4;
}

$reading = new MeterReading();
$localValue = $reading->units;
var_dump($localValue);
