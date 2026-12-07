<?php

function withReading(callable $use): mixed
{
    $active = true;
    $read = static function () use (&$active): int {
        if (!$active) {
            throw new LogicException('읽기 기간 종료');
        }
        return 21;
    };

    try {
        return $use($read);
    } finally {
        $active = false;
    }
}

$later = withReading(static function (Closure $read): Closure {
    echo '범위 안: ', $read(), PHP_EOL;
    return $read;
});

try {
    $later();
} catch (LogicException $error) {
    echo $error->getMessage(), PHP_EOL;
}
