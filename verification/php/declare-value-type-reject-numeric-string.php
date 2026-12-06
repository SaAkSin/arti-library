<?php

declare(strict_types=1);

class MeterReading
{
    public int $units = 4;
}

$reading = new MeterReading();
$reading->units = '9';
