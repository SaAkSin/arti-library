<?php

$work = tempnam(sys_get_temp_dir(), "arti-php-module-");
if ($work === false || !unlink($work) || !mkdir($work, 0700)) {
    throw new RuntimeException("임시 모듈 폴더를 만들 수 없음");
}

try {
    file_put_contents($work . "/reader.php", <<<'FILE_0'
<?php
require_once __DIR__ . '/labels.php';
require_once __DIR__ . '/labels.php';
echo \ParcelLabels\title(), "\n";
FILE_0
    );
    file_put_contents($work . "/labels.php", <<<'FILE_1'
<?php
namespace ParcelLabels;
echo "모듈 초기화\n";

function title()
{
    return '배송표';
}

if (realpath($_SERVER['SCRIPT_FILENAME']) === __FILE__) {
    echo "직접 실행\n";
}
FILE_1
    );
    require $work . "/reader.php";
    $process = proc_open([PHP_BINARY, "-n", $work . "/labels.php"],
        [1 => ["pipe", "w"], 2 => ["pipe", "w"]], $pipes);
    if (!is_resource($process)) {
        throw new RuntimeException("모듈을 직접 실행할 수 없음");
    }
    $stdout = stream_get_contents($pipes[1]);
    $stderr = stream_get_contents($pipes[2]);
    fclose($pipes[1]);
    fclose($pipes[2]);
    if (proc_close($process) !== 0 || $stderr !== "") {
        throw new RuntimeException("직접 실행 실패: " . $stderr);
    }
    echo $stdout;
} finally {
    unlink($work . "/reader.php");
    unlink($work . "/labels.php");
    rmdir($work);
}
