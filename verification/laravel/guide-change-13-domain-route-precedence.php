<?php

use Illuminate\Container\Container;
use Illuminate\Events\Dispatcher;
use Illuminate\Http\Request;
use Illuminate\Routing\Router;

$app = new Container();
$router = new Router(new Dispatcher($app), $app);
$router->get('/stock', fn () => '전체');
$router->domain('warehouse.example.test')->get('/stock', fn () => '창고');
$route = $router->getRoutes()->match(Request::create('http://warehouse.example.test/stock'));
echo $route->getDomain() === 'warehouse.example.test' ? '창고' : '전체';
