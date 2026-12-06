<?php

function depotCode(?object $delivery): ?string
{
    return $delivery?->depot?->code;
}

$deliveries = [null, (object) ['depot' => null], (object) ['depot' => (object) ['code' => 'N3']]];
foreach ($deliveries as $delivery) {
    var_export(depotCode($delivery));
    echo PHP_EOL;
}
