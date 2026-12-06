<?php

$routes = ['7' => 'draft', 7 => 'ready', 'pending' => null];
echo $routes[7], "\n";
echo array_key_exists('pending', $routes) ? "stored\n" : "missing\n";
echo isset($routes['pending']) ? "non-null\n" : "null-or-missing\n";
echo array_key_exists('unknown', $routes) ? "stored\n" : "missing\n";
