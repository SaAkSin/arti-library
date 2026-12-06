<?php

trait Displayable { public function name(): string { return '목록'; } }
final class Table { use Displayable { name as final; } }
echo (new ReflectionMethod(Table::class, 'name'))->isFinal() ? 'final' : '일반';
