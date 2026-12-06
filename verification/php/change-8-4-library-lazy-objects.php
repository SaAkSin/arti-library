<?php

final class Schedule { public int $count; }
$type = new ReflectionClass(Schedule::class);
$schedule = $type->newLazyGhost(static function (Schedule $entry): void { $entry->count = 4; });
echo $type->isUninitializedLazyObject($schedule) ? '대기,' : '초기화,';
echo $schedule->count;
