<?php

function recordCall(callable $action): Closure
{
    return static function (int $value) use ($action): int {
        echo '기록 시작', PHP_EOL;
        try {
            return $action($value);
        } finally {
            echo '기록 종료', PHP_EOL;
        }
    };
}

$original = static fn (int $value): int => $value * 2;
$wrapped = recordCall($original);
echo '원본: ', $original(21), PHP_EOL;
$result = $wrapped(21);
echo '감싼 결과: ', $result, PHP_EOL;
