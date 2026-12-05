<?php

function label(int $code): string
{
    return match ($code) {
        200 => 'ok',
        default => 'other',
    };
}
