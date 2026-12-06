<?php

abstract class Provider { abstract public function callback(): callable; }
final class NoticeProvider extends Provider
{
    public function callback(): Closure { return fn () => '알림'; }
}
echo (new NoticeProvider())->callback()();
