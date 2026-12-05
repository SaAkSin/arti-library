<?php

$printers = [];
foreach ([1, 2, 3] as $n) {
    $printers[] = function () use ($n): int {
        return $n;
    };
}
echo implode(',', array_map(fn (Closure $p): int => $p(), $printers)), "\n"; // 1,2,3
