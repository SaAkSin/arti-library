<?php

use Illuminate\Container\Container;
use Illuminate\Events\Dispatcher;
use Illuminate\Routing\Router;

$app = new Container();
$router = new Router(new Dispatcher($app), $app);
$router->get('/issues/open', fn () => '열림')->name('issues.index');
$router->get('/issues/archived', fn () => '보관')->name('issues.index');
$router->getRoutes()->refreshNameLookups();

echo $router->getRoutes()->getByName('issues.index')->uri();
