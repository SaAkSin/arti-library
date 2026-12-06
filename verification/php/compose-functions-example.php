<?php

function normalizeLabel(string $text): string
{
    return strtolower(trim($text));
}

function wrapLabel(string $text): string
{
    return '[' . $text . ']';
}

echo '  NAVY  ' |> normalizeLabel(...) |> wrapLabel(...);
