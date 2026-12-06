<?php

function holdReady(): Closure
{
    return static fn (): string => '준비';
}
echo holdReady() === holdReady() ? '같은 클로저' : '개별 클로저';
