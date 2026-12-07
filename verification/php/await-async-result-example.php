<?php

function runReading(bool $available): void
{
    $reading = new Fiber(function (): int {
        $value = Fiber::suspend('측정 대기');
        if ($value === null) {
            throw new RuntimeException('측정값 없음');
        }
        return $value;
    });

    echo $reading->start(), PHP_EOL;
    try {
        $reading->resume($available ? 21 : null);
        echo '수신 ', $reading->getReturn(), PHP_EOL;
    } catch (RuntimeException $error) {
        echo $error->getMessage(), PHP_EOL;
    }
}

runReading(true);
runReading(false);
