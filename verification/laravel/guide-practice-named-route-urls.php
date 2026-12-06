<?php

use Illuminate\Container\Container;
use Illuminate\Events\Dispatcher;
use Illuminate\Http\Request;
use Illuminate\Routing\Router;

$app = new Container();
$router = new Router(new Dispatcher($app), $app);

$router->get('/catalog', fn () => '목록')->name('catalog.index');

$router->getRoutes()->refreshNameLookups();
$urls = new \Illuminate\Routing\UrlGenerator(
    $router->getRoutes(),
    Request::create('http://library.example.test')
);
echo $urls->route('catalog.index', absolute: false);
