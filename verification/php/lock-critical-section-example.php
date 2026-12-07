<?php

$code = <<<'PHP'
$state = fopen($argv[1], 'r+');
if ($state === false) {
    exit(1);
}
$quantity = (int) $argv[2];
for ($index = 0; $index < 20; $index++) {
    if (!flock($state, LOCK_EX)) {
        exit(1);
    }
    try {
        rewind($state);
        [$count, $sum] = array_map('intval', explode(' ', trim(fgets($state))));
        $updated = ($count + 1) . ' ' . ($sum + $quantity) . PHP_EOL;
        rewind($state);
        if (!ftruncate($state, 0) || fwrite($state, $updated) !== strlen($updated) || !fflush($state)) {
            throw new RuntimeException('공유 값을 갱신하지 못했습니다.');
        }
    } finally {
        flock($state, LOCK_UN);
    }
}
fclose($state);
PHP;

$state = tmpfile();
if ($state === false) {
    throw new RuntimeException('임시 파일을 열지 못했습니다.');
}
try {
    fwrite($state, "0 0\n");
    fflush($state);
    $path = stream_get_meta_data($state)['uri'];
    $workers = [];
    foreach ([2, 3] as $quantity) {
        $child = proc_open([PHP_BINARY, '-n', '-r', $code, '--', $path, (string) $quantity], [], $pipes);
        if (!is_resource($child)) {
            throw new RuntimeException('작업을 시작하지 못했습니다.');
        }
        $workers[] = $child;
    }
    foreach ($workers as $child) {
        if (proc_close($child) !== 0) {
            throw new RuntimeException('자식 프로세스가 실패했습니다.');
        }
    }
    rewind($state);
    [$count, $sum] = explode(' ', trim(fgets($state)));
    echo '접수 ', $count, PHP_EOL;
    echo '합계 ', $sum, PHP_EOL;
} finally {
    fclose($state);
}
