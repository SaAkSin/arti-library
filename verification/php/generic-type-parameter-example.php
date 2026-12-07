<?php

/**
 * @template T
 * @param T $payload
 * @return array{payload: T}
 */
function wrapReading(mixed $payload): array
{
    return ['payload' => $payload];
}

echo wrapReading(4)['payload'] + 3, PHP_EOL;
echo strtoupper(wrapReading('north')['payload']), PHP_EOL;
