<?php

function readArea(string $prefix): string
{
    $area = 'B';
    $slot = Fiber::suspend($prefix . $area);
    return $prefix . $area . $slot;
}

$fiber = new Fiber(static function (): string {
    $prefix = 'D';
    return readArea($prefix) . ':완료';
});

echo $fiber->start(), ':', $fiber->isSuspended() ? '중단:' : '실행:';
$fiber->resume('7');
echo $fiber->getReturn(), ':', $fiber->isTerminated() ? '종료' : '열림';
