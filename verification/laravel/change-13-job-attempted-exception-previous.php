<?php

use Illuminate\Queue\Events\JobAttempted;

$event = new JobAttempted('database', null, true);

$listener = function (JobAttempted $event): string {
    return $event->exceptionOccurred ? '예외 있음' : '예외 없음';
};

echo $listener($event), PHP_EOL;
