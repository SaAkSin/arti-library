<?php

$observations = new WeakMap();
$source = new stdClass();
$value = 2;
$observations[$source] =& $value;
$value = 7;
echo $observations[$source];
