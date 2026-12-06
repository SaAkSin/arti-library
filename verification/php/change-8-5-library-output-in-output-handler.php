<?php

ob_start(static function (string $text): string {
    echo '부가 출력';
    return strtoupper($text);
});
echo 'logs';
ob_end_flush();
