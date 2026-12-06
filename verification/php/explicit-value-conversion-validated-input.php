<?php

foreach (array('42', '0', 'broken', '') as $raw) {
    $value = filter_var($raw, FILTER_VALIDATE_INT);
    echo $value === false ? "invalid\n" : "$value\n";
}
