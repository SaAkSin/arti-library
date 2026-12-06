<?php

enum ReceiptCode: string
{
    case Desk = 'desk-v1';
    case Counter = 'desk-v1';
}

echo ReceiptCode::Desk->value;
