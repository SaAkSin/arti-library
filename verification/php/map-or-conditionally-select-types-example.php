<?php

/**
 * @template T of int|string
 * @param T $sample
 * @return (T is int ? list<int> : string)
 */
function toWire(int|string $sample): array|string
{
    if (is_int($sample)) {
        return [$sample];
    }

    return strtoupper($sample);
}

echo count(toWire(21)), PHP_EOL;
echo strtolower(toWire('closed')), PHP_EOL;
