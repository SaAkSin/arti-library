<?php

function sensorValues(Fiber $sensor, iterable $preparedValues): Generator
{
    $sensor->start();
    foreach ($preparedValues as $value) {
        yield $sensor->resume($value);
    }
    $sensor->resume(null);
}

$sensor = new Fiber(function (): void {
    $value = Fiber::suspend();
    while ($value !== null) {
        $value = Fiber::suspend($value);
    }
});

foreach (sensorValues($sensor, [21, 23]) as $value) {
    echo $value, PHP_EOL;
}
echo $sensor->isTerminated() ? '종료' : '대기', PHP_EOL;
