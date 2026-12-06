<?php

function countTickets(...$groups)
{
    $total = 0;
    foreach ($groups as $count) {
        $total += $count;
    }
    return $total;
}

echo countTickets(), ' ', countTickets(3), ' ', countTickets(3, 5);
