<?php

use Illuminate\Container\Container;
use Illuminate\Events\Dispatcher;
use Illuminate\Http\Request;
use Illuminate\Routing\Router;

$app = new Container();
$router = new Router(new Dispatcher($app), $app);

$router->prefix('management')->name('management.')->group(function ($router): void {
    $router->get('/inventory', fn () => '목록')->name('inventory');
});

$router->getRoutes()->refreshNameLookups();
$named = $router->getRoutes()->getByName('management.inventory');
echo $named->uri(), ' / ', $named->getName();
