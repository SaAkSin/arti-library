<?php

final readonly class Span
{
    public function __construct(public int $days) {}

    public function withDays(int $days): self
    {
        return clone($this, ['days' => $days]);
    }
}
echo (new Span(2))->withDays(4)->days;
