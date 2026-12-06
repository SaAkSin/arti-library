<?php

use Illuminate\Container\Container;
use Illuminate\Events\Dispatcher;
use Illuminate\Http\Request;
use Illuminate\Routing\Router;

$app = new Container();
$router = new Router(new Dispatcher($app), $app);

final class ExportCatalog
{
    public function __invoke(): string
    {
        return '내보냄';
    }
}

$router->get('/catalog/export', ExportCatalog::class);
echo $router->dispatch(Request::create('/catalog/export'))->getContent();
