<?php

$original = ['size' => 'small', 'color' => 'blue'];
$updated = $original;
$updated['size'] = 'large';

echo $original['size'], ':', $updated['size'], ':', $updated['color'];
