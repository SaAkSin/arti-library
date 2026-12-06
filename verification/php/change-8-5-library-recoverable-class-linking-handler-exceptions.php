<?php

interface ExtensionPoint extends IteratorAggregate {}
set_error_handler(static function (int $level, string $message): never { throw new LogicException('진단'); });
try {
    class LinkedNode implements ExtensionPoint
    {
        public function getIterator() { return new ArrayIterator([]); }
    }
} catch (LogicException $error) {
    echo class_exists('LinkedNode', false) ? '연결됨' : '연결 전';
}
