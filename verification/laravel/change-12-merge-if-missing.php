<?php

// 점 표기 키를 mergeIfMissing으로 넣고 요청 값 전체를 출력한다.
use Illuminate\Http\Request;

$request = Request::create('/profile', 'POST', ['user' => ['first_name' => 'Mina']]);
$request->mergeIfMissing(['user.last_name' => 'Kim']);

echo json_encode($request->all()), PHP_EOL;
