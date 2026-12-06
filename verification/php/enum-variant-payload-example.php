<?php

final class DeskReceipt
{
    public function __construct(public int $counter)
    {
    }
}

final class LockerReceipt
{
    public function __construct(public string $pin)
    {
    }
}

function describe(DeskReceipt|LockerReceipt $receipt): string
{
    if ($receipt instanceof DeskReceipt) {
        return '창구 ' . $receipt->counter;
    }

    return '보관함 ' . $receipt->pin;
}

echo describe(new DeskReceipt(4)), ':', describe(new LockerReceipt('L7'));
