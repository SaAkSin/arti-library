<?php

readonly class Tile
{
    public function __construct(public int $width)
    {
    }
}
echo (new Tile(12))->width;
