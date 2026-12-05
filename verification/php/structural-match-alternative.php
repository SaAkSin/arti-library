<?php

function describe(array $point): string
{
    if (array_is_list($point) && count($point) === 2) {
        [$x, $y] = $point;
        return "2차원 ($x, $y)";
    }
    if (isset($point['x'], $point['y'], $point['z'])) {
        return "3차원 ({$point['x']}, {$point['y']}, {$point['z']})";
    }
    return '알 수 없는 모양';
}

echo describe([1, 2]), "\n";
echo describe(['x' => 1, 'y' => 2, 'z' => 3]), "\n";
echo describe([1]), "\n";
