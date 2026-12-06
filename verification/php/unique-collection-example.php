<?php

$seen = [];
foreach ([7, '7', 7, 8] as $value) {
    if (!in_array($value, $seen, true)) {
        $seen[] = $value;
    }
}

var_dump(count($seen), in_array('7', $seen, true), in_array('8', $seen, true));
