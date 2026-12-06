<?php

set_error_handler(static function (int $level, string $message): bool {
    echo class_exists('Link', false) ? '연결됨,' : '연결 전,';
    return true;
});
interface ExtensionPoint extends IteratorAggregate {}
class Link implements ExtensionPoint
{
    public function getIterator() { return new ArrayIterator([]); }
}
echo '완료';
