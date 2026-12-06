<?php

use Illuminate\Foundation\Configuration\Middleware;
use Illuminate\Foundation\Http\Middleware\PreventRequestForgery;

$middleware = new Middleware();
$middleware->preventRequestForgery();

echo in_array(PreventRequestForgery::class, $middleware->getMiddlewareGroups()['web'], true)
    ? '웹 그룹 보호'
    : '그룹 확인 필요';
