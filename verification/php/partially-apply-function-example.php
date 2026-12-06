<?php

function badgeLine(string $prefix, string $name, string $ending): string
{
    return $prefix . $name . $ending;
}

$book = badgeLine('책: ', ?, ?);
echo $book('지도', '.'), ':', $book('수첩', '!');
