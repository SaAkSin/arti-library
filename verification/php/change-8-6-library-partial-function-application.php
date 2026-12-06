<?php

function joinTag(string $category, string $label = '일반'): string { return "$category/$label"; }
$tag = joinTag('할 일', ?);
echo $tag('회의'), ',';
try {
    $tag();
} catch (ArgumentCountError) {
    echo '필수';
}
