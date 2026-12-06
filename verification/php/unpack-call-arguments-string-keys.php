<?php

function seatLabel($row, $seat)
{
    return $row . '-' . $seat;
}

$position = ['seat' => 4, 'row' => 'B'];
echo seatLabel(...$position);
