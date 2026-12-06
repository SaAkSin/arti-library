<?php

interface ReceiptLabel
{
    public function label(): string;
}

abstract class StandardLabel implements ReceiptLabel
{
    abstract protected function location(): string;

    public function label(): string
    {
        return '수령: ' . $this->location();
    }
}

final class DeskLabel extends StandardLabel
{
    protected function location(): string
    {
        return '창구';
    }
}

final class LockerLabel extends StandardLabel
{
    protected function location(): string
    {
        return '보관함';
    }

    public function label(): string
    {
        return '비대면: ' . $this->location();
    }
}

echo (new DeskLabel())->label(), ':', (new LockerLabel())->label();
