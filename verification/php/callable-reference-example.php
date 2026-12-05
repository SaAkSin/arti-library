<?php

$lengths = array_map(strlen(...), ['a', 'bb', 'ccc']);
echo implode(',', $lengths), "\n"; // 1,2,3
$old = array_map('strlen', ['a', 'bb', 'ccc']);
echo implode(',', $old), "\n";
final class Greeter
{
    public function hello(string $name): string
    {
        return "안녕 $name";
    }
}

echo implode(',', array_map((new Greeter())->hello(...), ['a', 'b'])), "\n";
