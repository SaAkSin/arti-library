<?php

use Illuminate\Foundation\Http\Middleware\PreventRequestForgery;
use Illuminate\Foundation\Http\Middleware\VerifyCsrfToken;
use Illuminate\Routing\Route;

// 새 이름의 클래스가 실제로 있는지 먼저 확인한다(없으면 ReflectionException).
$class = new ReflectionClass(PreventRequestForgery::class);

$route = (new Route('POST', '/webhooks/payment', fn () => 'ok'))
    ->withoutMiddleware([PreventRequestForgery::class]);

echo $class->getShortName(), PHP_EOL;
echo implode(',', array_map('class_basename', $route->excludedMiddleware())), PHP_EOL;
echo is_subclass_of(VerifyCsrfToken::class, PreventRequestForgery::class) ? '옛 이름은 새 클래스를 잇는 별칭' : '별칭 아님', PHP_EOL;
