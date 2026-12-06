<?php

function continuePresent($value, callable $next)
{
    return $value === null ? null : $next($value);
}

$reserve = static fn(int $number): ?int => $number < 0 ? null : $number;
$describe = static function (int $number): string {
    echo '호출,';
    return '칸 ' . $number;
};

foreach ([0, -1, null] as $first) {
    $outcome = continuePresent(continuePresent($first, $reserve), $describe);
    echo $outcome === null ? '없음;' : $outcome . ';';
}
