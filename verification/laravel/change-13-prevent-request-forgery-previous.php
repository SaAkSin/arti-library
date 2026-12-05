<?php

use Illuminate\Foundation\Http\Middleware\VerifyCsrfToken;
use Illuminate\Routing\Route;

$route = (new Route('POST', '/webhooks/payment', fn () => 'ok'))
    ->withoutMiddleware([VerifyCsrfToken::class]);

echo implode(',', array_map('class_basename', $route->excludedMiddleware())), PHP_EOL;
$doc = (string) (new ReflectionClass(VerifyCsrfToken::class))->getDocComment();
echo str_contains($doc, '@deprecated') ? '폐기 표시 있음' : '폐기 표시 없음', PHP_EOL;
