<?php

function loadBatch($original)
{
    try {
        throw $original;
    } catch (Exception $source) {
        throw new Exception('묶음 읽기 실패', 0, $source);
    }
}

$original = new Exception('장치 기록 없음');
try {
    loadBatch($original);
} catch (Exception $wrapped) {
    echo $wrapped->getMessage(), "\n";
    echo $wrapped->getPrevious()->getMessage(), "\n";
    var_dump($wrapped->getPrevious() === $original);
}
