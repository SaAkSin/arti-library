<?php

foreach ([200, 201, 404, 500] as $code) {
$label = match ($code) {
    200, 201 => 'ok',
    404 => 'missing',
    default => 'other',
};
    echo $label, "\n";
}
