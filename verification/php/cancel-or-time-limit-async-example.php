<?php

class StopReading extends RuntimeException
{
}

$work = new Fiber(function (): void {
    try {
        echo '대기', PHP_EOL;
        Fiber::suspend();
        echo '측정 완료', PHP_EOL;
    } finally {
        echo '정리', PHP_EOL;
    }
});

$work->start();
echo '취소 요청', PHP_EOL;
try {
    $work->throw(new StopReading());
} catch (StopReading $error) {
    echo $work->isTerminated() ? '취소 확인' : '대기 중', PHP_EOL;
}
