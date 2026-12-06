<?php

final class Rack
{
    public function __construct(public string $code, public int $capacity)
    {
    }
}

$rack = new Rack('서가 A', 12);
echo $rack->code, ':', $rack->capacity;
