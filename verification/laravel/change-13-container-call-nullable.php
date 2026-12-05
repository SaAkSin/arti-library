<?php

// 바인딩하지 않은 클래스를 nullable 기본값 null로 받는 함수를 Container::call로 부른다.
use Illuminate\Container\Container;

class ReportClock
{
}

$container = new Container();

$optional = $container->call(function (?ReportClock $clock = null) {
    return $clock === null ? 'null' : class_basename($clock);
});
$required = $container->call(function (ReportClock $clock) {
    return class_basename($clock);
});

echo 'nullable 기본값: ', $optional, PHP_EOL;
echo '기본값 없음: ', $required, PHP_EOL;
