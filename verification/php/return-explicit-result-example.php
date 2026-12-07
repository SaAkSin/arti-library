<?php

function remainingSlots($reserved)
{
    if ($reserved > 4) {
        return ['ok' => false, 'reason' => '예약 상한 초과'];
    }
    return ['ok' => true, 'remaining' => 4 - $reserved];
}

foreach ([4, 5] as $reserved) {
    $result = remainingSlots($reserved);
    echo $result['ok'] ? $result['remaining'] : $result['reason'], "\n";
}
