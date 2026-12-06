<?php

function readBatch($shouldFail)
{
    $stream = fopen('php://memory', 'w+');
    if ($stream === false) {
        throw new RuntimeException('열기 실패');
    }
    try {
        if ($shouldFail) {
            throw new RuntimeException('읽기 실패');
        }
        return '읽기 완료';
    } finally {
        fclose($stream);
        echo is_resource($stream) ? "열림\n" : "닫음\n";
    }
}

foreach (array(false, true) as $shouldFail) {
    try {
        echo readBatch($shouldFail), "\n";
    } catch (RuntimeException $problem) {
        echo $problem->getMessage(), "\n";
    }
}
