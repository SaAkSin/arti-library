<?php

use Composer\InstalledVersions;
use Illuminate\Cache\CacheManager;
use Illuminate\Config\Repository;
use Illuminate\Foundation\Application;

final class CatalogSnapshot
{
    public function __construct(public int $count) {}
}

$app = new Application(__DIR__);
$cacheConfig = require InstalledVersions::getInstallPath('laravel/laravel').'/config/cache.php';
$cacheConfig['stores']['array'] = ['driver' => 'array', 'serialize' => true];
$config = new Repository(['cache' => $cacheConfig]);
$app->instance('config', $config);

echo $config->has('cache.serializable_classes') ? '기본 제한 / ' : '키 없음 / ';
$baseline = (new CacheManager($app))->store('array');
$baseline->put('listing', new CatalogSnapshot(6), 60);
$snapshot = $baseline->get('listing');
echo $snapshot instanceof CatalogSnapshot ? $snapshot->count : '제한';
echo PHP_EOL;

$config->set('cache.serializable_classes', [CatalogSnapshot::class]);
$allowed = (new CacheManager($app))->store('array');
$allowed->put('listing', new CatalogSnapshot(6), 60);
echo '허용 명시 / ', $allowed->get('listing')->count;
