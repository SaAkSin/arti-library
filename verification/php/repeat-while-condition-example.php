<?php

$stock = 3;
while ($stock > 0) {
    echo $stock, PHP_EOL;
    $stock = $stock > 1 ? $stock - 2 : 0;
}
echo '남은 수량: ', $stock;
