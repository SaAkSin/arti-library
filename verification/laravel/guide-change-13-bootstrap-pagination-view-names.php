<?php

use Illuminate\Pagination\Paginator;

Paginator::useBootstrapThree();
echo Paginator::$defaultView, PHP_EOL, Paginator::$defaultSimpleView;
