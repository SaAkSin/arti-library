<?php

class Sale
{
    public function __construct(public readonly int $score) {}
    public function __clone()
    {
        $reference = &$this->score;
        $reference = 9;
    }
}
echo (clone new Sale(2))->score;
