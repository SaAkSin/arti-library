<?php

function countCrates($remaining)
{
    if ($remaining <= 0) {
        return 0;
    }

    return 1 + countCrates($remaining - 1);
}

echo countCrates(0), ':', countCrates(4);
