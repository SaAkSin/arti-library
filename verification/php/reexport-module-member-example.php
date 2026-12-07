<?php

$work = tempnam(sys_get_temp_dir(), "arti-php-module-");
if ($work === false || !unlink($work) || !mkdir($work, 0700)) {
    throw new RuntimeException("임시 모듈 폴더를 만들 수 없음");
}

try {
    file_put_contents($work . "/reader.php", <<<'FILE_0'
<?php
require_once __DIR__ . '/public_api.php';

echo \ParcelApi\label(), "\n";
var_dump(function_exists('ParcelApi\leafLabel'));
FILE_0
    );
    file_put_contents($work . "/public_api.php", <<<'FILE_1'
<?php
namespace ParcelApi;
use function ParcelInternal\formatLabel as leafLabel;

require_once __DIR__ . '/internal.php';

function label()
{
    return leafLabel();
}
FILE_1
    );
    file_put_contents($work . "/internal.php", <<<'FILE_2'
<?php
namespace ParcelInternal;
function formatLabel() { return '배송표'; }
FILE_2
    );
    require $work . "/reader.php";
} finally {
    unlink($work . "/reader.php");
    unlink($work . "/public_api.php");
    unlink($work . "/internal.php");
    rmdir($work);
}
