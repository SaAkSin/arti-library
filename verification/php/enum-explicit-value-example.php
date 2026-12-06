<?php

enum ReceiptCode: string
{
    case Desk = 'desk-v1';
    case Locker = 'locker-v1';
}

$code = ReceiptCode::Desk;
echo $code->name, ':', $code->value, ':', ReceiptCode::Locker->value;
