<?php

final class Weight
{
    private int $grams;

    public function __construct(int $grams)
    {
        $this->grams = $grams;
    }

    public function plus(Weight $other): Weight
    {
        return new Weight($this->grams + $other->grams);
    }

    public function grams(): int
    {
        return $this->grams;
    }
}

$left = new Weight(250);
$right = new Weight(90);
echo $left->plus($right)->grams(), ':', $left->grams(), ':';
try {
    $left + $right;
} catch (TypeError $error) {
    echo '연산자 거부';
}
