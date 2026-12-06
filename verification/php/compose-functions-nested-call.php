<?php

$normalize = static fn(string $text): string => strtolower(trim($text));
$label = static fn(string $text): string => '[' . $text . ']';
echo $label($normalize('  NAVY  '));
