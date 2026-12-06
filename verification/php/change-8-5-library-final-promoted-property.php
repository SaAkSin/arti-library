<?php

class Cart
{
    public function __construct(final public int $size) {}
}
echo (new Cart(9))->size;
