<?php

declare(strict_types=1);

function seatCode(int $number): string
{
    return 'N' . $number;
}

echo seatCode('4');
