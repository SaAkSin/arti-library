<?php

use Illuminate\Container\Container;
use Illuminate\Events\Dispatcher;
use Illuminate\Http\Request;
use Illuminate\Routing\Router;

$app = new Container();
$router = new Router(new Dispatcher($app), $app);

final class ReportTitle
{
    public string $label = '월간 보고';
}

final class PublishReport
{
    public function __construct(private ReportTitle $title) {}

    public function show(): string
    {
        return $this->title->label;
    }
}

$router->get('/reports/current', [PublishReport::class, 'show']);
echo $router->dispatch(Request::create('/reports/current'))->getContent();
