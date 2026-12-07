<?php

$work = new Fiber(function (): string {
    try {
        Fiber::suspend();
        return '수집 완료';
    } finally {
        echo '자원 정리', PHP_EOL;
    }
});

echo '진입', PHP_EOL;
$work->start();
echo '재개', PHP_EOL;
$work->resume();
echo $work->getReturn(), PHP_EOL;
