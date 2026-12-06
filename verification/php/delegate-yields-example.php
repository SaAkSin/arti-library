<?php

function deskSlots()
{
    yield 'D4';
    yield 'D7';
    return 2;
}

function shipmentSlots()
{
    $count = yield from deskSlots();
    yield '창구 수=' . $count;
    return '목록 완료';
}

$slots = shipmentSlots();
foreach ($slots as $slot) {
    echo $slot, ':';
}
echo $slots->getReturn();
