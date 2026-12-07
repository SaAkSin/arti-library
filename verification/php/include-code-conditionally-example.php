<?php

$reportEnabled = false;
if ($reportEnabled) {
    function extraReport(): int
    {
        return 21;
    }
}

echo function_exists('extraReport') ? '추가 기능 등록' : '기본 기능 실행', PHP_EOL;
