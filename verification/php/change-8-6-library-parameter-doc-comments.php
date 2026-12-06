<?php

function move(
    /** 선반 번호 */
    int $shelf
): void {}
$parameter = (new ReflectionFunction('move'))->getParameters()[0];
echo str_contains($parameter->getDocComment(), '선반 번호') ? '주석 있음' : '주석 없음';
