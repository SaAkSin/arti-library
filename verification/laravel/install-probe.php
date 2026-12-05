<?php

// 설치한 Laravel을 이 PHP에서 불러와 버전과 간단한 동작을 확인한다.
use Illuminate\Foundation\Application;

$app = new Application(sys_get_temp_dir());
echo $app->version(), PHP_EOL;
echo collect([1, 2, 3])->map(fn (int $n) => $n * 2)->sum(), PHP_EOL;
