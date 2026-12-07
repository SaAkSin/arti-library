<?php

$work = tempnam(sys_get_temp_dir(), "arti-php-module-");
if ($work === false || !unlink($work) || !mkdir($work, 0700)) {
    throw new RuntimeException("임시 모듈 폴더를 만들 수 없음");
}

try {
    file_put_contents($work . "/reader.php", <<<'FILE_0'
<?php
use function SelectedLabels\labelText;

var_dump(function_exists('SelectedLabels\labelText'));
require_once __DIR__ . '/selected.php';
echo labelText(), "\n";
var_dump(function_exists('SelectedLabels\batchCode'));
FILE_0
    );
    file_put_contents($work . "/selected.php", <<<'FILE_1'
<?php
namespace SelectedLabels;
function labelText() { return '배송표'; }
function batchCode() { return 'B-7'; }
FILE_1
    );
    require $work . "/reader.php";
} finally {
    unlink($work . "/reader.php");
    unlink($work . "/selected.php");
    rmdir($work);
}
