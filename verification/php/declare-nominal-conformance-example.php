<?php

interface ReceiptSource
{
    public function receipt();
}

class CounterSource implements ReceiptSource
{
    public function receipt()
    {
        return '창구 영수증';
    }
}

$counter = new CounterSource();
echo $counter->receipt(), ':', $counter instanceof ReceiptSource ? '계약 충족' : '계약 없음';
