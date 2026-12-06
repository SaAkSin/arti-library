<?php

use Composer\InstalledVersions;
use Illuminate\Support\Arr;

$manifest = json_decode(
    file_get_contents(InstalledVersions::getInstallPath('laravel/framework').'/composer.json'),
    true,
    flags: JSON_THROW_ON_ERROR
);
echo isset($manifest['require']['symfony/polyfill-php85'])
    ? '프레임워크 직접 요구'
    : '프레임워크 직접 요구 없음';
echo ' / ', Arr::first([2, 6, 8], fn (int $value): bool => $value > 3);
