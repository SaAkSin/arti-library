<?php

function continueSuccess(array $result, callable $next): array
{
    return $result['ok'] ? $next($result['value']) : $result;
}

$reserve = static fn(int $count): array => $count > 2
    ? ['ok' => false, 'error' => '재고 부족']
    : ['ok' => true, 'value' => $count];
$label = static function (int $count): array {
    echo '라벨,';
    return ['ok' => true, 'value' => "묶음 $count"];
};

$starts = [
    ['ok' => true, 'value' => 2],
    ['ok' => true, 'value' => 3],
    ['ok' => false, 'error' => '주문 없음'],
];

foreach ($starts as $start) {
    $result = continueSuccess(continueSuccess($start, $reserve), $label);
    echo $result['ok'] ? $result['value'] . ';' : $result['error'] . ';';
}
