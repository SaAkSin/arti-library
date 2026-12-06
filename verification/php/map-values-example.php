<?php

$weights = ['west' => 2, 'east' => 4];
$grams = array_map(static fn(int $kg): int => $kg * 1000, $weights);

echo implode(',', array_keys($grams)), ':', implode(',', $grams);
