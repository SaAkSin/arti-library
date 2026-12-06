<?php

use Illuminate\Queue\Events\QueueBusy;

$event = new QueueBusy('redis-catalog', 'reports', 24);
echo $event->connectionName ?? $event->connection;
echo property_exists($event, 'connectionName') ? ' / 새 이름' : ' / 이전 이름';
