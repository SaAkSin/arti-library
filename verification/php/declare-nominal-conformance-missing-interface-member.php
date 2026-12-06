<?php

interface ReceiptSource
{
    public function receipt();
}

class CounterSource implements ReceiptSource
{
}
