<?php

interface ReceiptLabel
{
    public function label();
}

class DeskLabel implements ReceiptLabel
{
    public function label()
    {
        return '창구';
    }
}

class LockerLabel implements ReceiptLabel
{
    public function label()
    {
        return '보관함';
    }
}

function printLabel(ReceiptLabel $item)
{
    echo '[' . $item->label() . ']';
}

printLabel(new DeskLabel());
printLabel(new LockerLabel());
