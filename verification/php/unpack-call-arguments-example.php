<?php

function seatLabel($row, $seat)
{
    return $row . '-' . $seat;
}

$position = ['B', 4];
echo seatLabel(...$position);
