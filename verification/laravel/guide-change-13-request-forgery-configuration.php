<?php

use Illuminate\Foundation\Configuration\Middleware;

$api = new ReflectionMethod(Middleware::class, 'preventRequestForgery');
echo implode(',', array_map(
    static fn (ReflectionParameter $parameter) => $parameter->getName(),
    $api->getParameters()
));
