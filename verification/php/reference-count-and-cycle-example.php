<?php

final class Station
{
    public ?Station $partner = null;
}

$wasEnabled = gc_enabled();
gc_disable();
try {
    $east = new Station();
    $west = new Station();
    $east->partner = $west;
    $west->partner = $east;
    $observer = WeakReference::create($east);
    unset($east, $west);

    echo $observer->get() !== null ? '순환 남음' : '대상 없음', PHP_EOL;
    gc_collect_cycles();
    echo $observer->get() === null ? '순환 정리 확인' : '순환 남음', PHP_EOL;
} finally {
    if ($wasEnabled) {
        gc_enable();
    }
}
