<?php

$counts = [3, 8, 5, 12];
$selected = [];
foreach ($counts as $count) {
    if ($count >= 8) {
        $selected[] = $count * 2;
    }
}

echo implode(',', $selected), "\n";
echo implode(',', $counts), "\n";
