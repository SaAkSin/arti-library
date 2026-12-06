<?php

function sumRowsTail(int $left, int $total): int
{
    if ($left <= 0) {
        return $total;
    }

    return sumRowsTail($left - 1, $total + $left);
}

function sumRowsLoop(int $left, int $total): int
{
    while ($left > 0) {
        $total += $left;
        --$left;
    }

    return $total;
}

echo sumRowsTail(0, 3), ':', sumRowsTail(4, 3), ':', sumRowsLoop(4, 3);
