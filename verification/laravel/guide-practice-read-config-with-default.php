<?php

use Illuminate\Config\Repository;
use Illuminate\Container\Container;

$app = new Container();
Container::setInstance($app);
$app->instance('config', new Repository(['reports' => ['channel' => 'catalog']]));

$channel = config('reports.channel', 'standard');

echo $channel, ' / ', config('reports.fallback', 'standard');
