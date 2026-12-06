<?php

$items = new WeakMap();
$key = new stdClass();
$items[$key] = ['parent' => $key];
unset($key);
gc_collect_cycles();
echo count($items);
