<?php

$work = tempnam(sys_get_temp_dir(), "arti-php-module-");
if ($work === false || !unlink($work) || !mkdir($work, 0700)) {
    throw new RuntimeException("임시 모듈 폴더를 만들 수 없음");
}

try {
    file_put_contents($work . "/reader.php", <<<'FILE_0'
<?php
use function InboundLabels\name as inboundName;
use function OutboundLabels\name as outboundName;

require_once __DIR__ . '/directions.php';
echo inboundName(), ' / ', outboundName(), "\n";
FILE_0
    );
    file_put_contents($work . "/directions.php", <<<'FILE_1'
<?php
namespace InboundLabels { function name() { return '입고'; } }
namespace OutboundLabels { function name() { return '출고'; } }
FILE_1
    );
    require $work . "/reader.php";
} finally {
    unlink($work . "/reader.php");
    unlink($work . "/directions.php");
    rmdir($work);
}
