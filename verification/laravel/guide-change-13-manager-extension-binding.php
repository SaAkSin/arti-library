<?php

use Illuminate\Config\Repository;
use Illuminate\Container\Container;
use Illuminate\Support\Manager;

class StorageMode extends Manager
{
    public function getDefaultDriver() { return 'sample'; }
}
class CatalogProvider
{
    public function configure(StorageMode $manager): void
    {
        $manager->extend('sample', function () {
            return (new ReflectionClass($this))->getShortName();
        });
    }
}
$app = new Container();
$app->instance('config', new Repository());
$manager = new StorageMode($app);
(new CatalogProvider())->configure($manager);
echo $manager->driver();
