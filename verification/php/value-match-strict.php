<?php

$code = '200';
echo match ($code) {
    200 => 'int 200',
    default => 'other',
}, "\n";
switch ($code) {
    case 200:
        echo "switch는 느슨한 비교로 맞음\n";
        break;
    default:
        echo "switch도 맞지 않음\n";
}
