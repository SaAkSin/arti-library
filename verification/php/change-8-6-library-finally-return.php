<?php

function evaluateJob(): string
{
    try {
        return '작업';
    } finally {
        return '정리';
    }
}
echo evaluateJob();
