<?php

use Illuminate\Queue\Events\JobAttempted;

$event = new JobAttempted('database', null, new RuntimeException('결제 서버 응답 없음'));

$listener = function (JobAttempted $event): string {
    return $event->exception?->getMessage() ?? '예외 없음';
};

echo $listener($event), PHP_EOL;
