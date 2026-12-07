<?php

function startReading(string $station): Fiber
{
    $work = new Fiber(function () use ($station): string {
        if (!Fiber::suspend()) {
            throw new RuntimeException($station . ' 실패');
        }
        return $station . ' 완료';
    });
    $work->start();
    echo $station, ' 대기', PHP_EOL;
    return $work;
}

$north = startReading('북쪽');
$south = startReading('남쪽');

try {
    $south->resume(false);
} catch (RuntimeException $error) {
    echo $error->getMessage(), PHP_EOL;
}
$north->resume(true);
echo $north->getReturn(), PHP_EOL;
