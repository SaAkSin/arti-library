<?php

final class Cabinet
{
    public private(set) int $stock = 2;

    public function restock(): void
    {
        ++$this->stock;
    }
}

$cabinet = new Cabinet();
$cabinet->restock();
echo $cabinet->stock, ':';
try {
    $cabinet->stock = 0;
} catch (Error $error) {
    echo '외부 쓰기 거부';
}
