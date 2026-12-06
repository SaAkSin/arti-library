<?php

$text = "A한😀e\u{0301}";
$points = preg_match_all('/./us', $text);
$clusters = preg_match_all('/\X/u', $text);
if ($points === false || $clusters === false) {
    throw new RuntimeException('UTF-8 계산 실패');
}

echo strlen($text), ' ', $points, ' ', $clusters, "\n";
echo bin2hex(substr($text, 1, 1)), "\n";
