<?php

function shelfSlots($rows, $slotsPerRow)
{
    return $rows * $slotsPerRow;
}

echo shelfSlots(3, 7), ':', shelfSlots(3, 7);
