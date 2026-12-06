<?php

$point = new readonly class (9) {
    public function __construct(public int $x) {}
};
echo $point->x;
