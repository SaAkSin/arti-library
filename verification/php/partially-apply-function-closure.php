<?php

function badgeLine(string $prefix, string $name, string $ending): string
{
    return $prefix . $name . $ending;
}

$prefix = '책: ';
$book = static fn(string $name, string $ending): string => badgeLine($prefix, $name, $ending);
echo $book('지도', '.'), ':', $book('수첩', '!');
