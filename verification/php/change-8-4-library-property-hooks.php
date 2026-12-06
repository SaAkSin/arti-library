<?php

final class Item
{
    public string $code {
        set => strtoupper($value);
    }
}
$item = new Item();
$item->code = 'p17';
echo $item->code;
