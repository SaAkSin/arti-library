<?php

enum Direction
{
    case North;

    public function __debugInfo(): array { return ['label' => '북쪽']; }
}
ob_start();
var_dump(Direction::North);
echo str_contains(ob_get_clean(), '북쪽') ? '표시' : '없음';
