<?php

final class ResourceEntry
{
    public function __destruct() { Fiber::suspend('대기'); }
}
$fiber = new Fiber(static function (): void { $entry = new ResourceEntry(); });
echo $fiber->start();
$fiber->resume();
