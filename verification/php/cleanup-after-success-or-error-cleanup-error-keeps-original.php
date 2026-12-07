<?php

try {
    try {
        throw new RuntimeException('읽기 실패');
    } finally {
        throw new RuntimeException('정리 실패');
    }
} catch (RuntimeException $problem) {
    echo $problem->getMessage(), "\n";
    echo $problem->getPrevious()->getMessage(), "\n";
}
