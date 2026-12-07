<?php

final class Barometer
{
    public function unit(): string
    {
        return 'hPa';
    }
}

/**
 * @template T of object
 * @param class-string<T> $class
 * @return T
 */
function makeReadingSource(string $class): object
{
    return new $class();
}

echo makeReadingSource(Barometer::class)->unit(), PHP_EOL;
