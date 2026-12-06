<?php

declare(strict_types=1);

enum ReceiptCode: string
{
    case Desk = 'desk-v1';
    case Locker = 'locker-v1';
}

foreach (['desk-v1', 'Desk', 'unknown'] as $input) {
    $code = ReceiptCode::tryFrom($input);
    echo $code === null ? '알 수 없음;' : $code->name . ';';
}

try {
    ReceiptCode::from('unknown');
} catch (ValueError $error) {
    echo 'ValueError';
}
