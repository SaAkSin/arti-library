<?php

interface ReceiptLabel
{
    public function label();
}

class UnlistedLabel
{
    public function label()
    {
        return '창구';
    }
}

function printLabel(ReceiptLabel $item)
{
    echo $item->label();
}

printLabel(new UnlistedLabel());
