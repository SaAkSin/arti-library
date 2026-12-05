<?php

use Illuminate\Container\Container;
use Illuminate\Events\Dispatcher;
use Illuminate\Http\Request;
use Illuminate\Routing\Router;
use Illuminate\Support\Facades\Facade;
use Illuminate\Support\Facades\Route;

class ArticleController
{
    public function show(string $slug): string
    {
        return "글: {$slug}";
    }
}

// Route 파사드를 쓰기 위한 최소 준비(애플리케이션에서는 프레임워크가 해 준다)
$container = new Container();
$container->instance('router', $router = new Router(new Dispatcher($container), $container));
Facade::setFacadeApplication($container);

Route::get('/articles/{slug}', [ArticleController::class, 'show']);

$response = $router->dispatch(Request::create('/articles/hello'));
echo $response->getContent(), PHP_EOL;
