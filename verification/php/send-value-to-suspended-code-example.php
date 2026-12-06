<?php

function receiptTotal()
{
    $count = yield '수량?';
    yield '합계=' . ($count * 3);
}

$receipt = receiptTotal();
echo $receipt->current(), ':', $receipt->send(4), ':';
$receipt->next();
echo $receipt->valid() ? '열림' : '끝';

$unstarted = receiptTotal();
echo ':', $unstarted->send(0);
