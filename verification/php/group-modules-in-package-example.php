<?php

$work = tempnam(sys_get_temp_dir(), "arti-php-module-");
if ($work === false || !unlink($work) || !mkdir($work, 0700)) {
    throw new RuntimeException("임시 모듈 폴더를 만들 수 없음");
}

try {
    mkdir($work . "/src", 0700);
    file_put_contents($work . "/reader.php", <<<'FILE_0'
<?php
$manifest = json_decode(file_get_contents(__DIR__ . '/composer.json'), true);
require __DIR__ . '/autoload.php';

echo $manifest['name'], "\n";
echo \ParcelPack\Label::title(), "\n";
FILE_0
    );
    file_put_contents($work . "/composer.json", <<<'FILE_1'
{
    "name": "arti-example/parcel-labels",
    "autoload": {"psr-4": {"ParcelPack\\": "src/"}}
}
FILE_1
    );
    file_put_contents($work . "/autoload.php", <<<'FILE_2'
<?php
$config = json_decode(file_get_contents(__DIR__ . '/composer.json'), true);
spl_autoload_register(function ($class) use ($config) {
    $prefix = 'ParcelPack\\';
    if (strpos($class, $prefix) === 0) {
        $base = $config['autoload']['psr-4'][$prefix];
        $relative = str_replace('\\', '/', substr($class, strlen($prefix)));
        require __DIR__ . '/' . $base . $relative . '.php';
    }
});
FILE_2
    );
    file_put_contents($work . "/src/Label.php", <<<'FILE_3'
<?php
namespace ParcelPack;
class Label
{
    public static function title() { return '배송표'; }
}
FILE_3
    );
    require $work . "/reader.php";
} finally {
    unlink($work . "/reader.php");
    unlink($work . "/composer.json");
    unlink($work . "/autoload.php");
    unlink($work . "/src/Label.php");
    rmdir($work . "/src");
    rmdir($work);
}
