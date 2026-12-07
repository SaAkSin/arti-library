<?php

$code = <<<'PHP'
$local = (int) $argv[1] + 1;
if (file_put_contents($argv[2], (string) $local) === false) {
    exit(1);
}
echo $local, PHP_EOL;
PHP;

$sharedFile = tmpfile();
if ($sharedFile === false) {
    throw new RuntimeException('임시 파일을 열지 못했습니다.');
}
try {
    $original = 0;
    $path = stream_get_meta_data($sharedFile)['uri'];
    $child = proc_open([PHP_BINARY, '-n', '-r', $code, '--', (string) $original, $path], [1 => ['pipe', 'w']], $pipes);
    if (!is_resource($child)) {
        throw new RuntimeException('작업을 시작하지 못했습니다.');
    }
    $local = trim(stream_get_contents($pipes[1]));
    fclose($pipes[1]);
    if (proc_close($child) !== 0) {
        throw new RuntimeException('자식 프로세스가 실패했습니다.');
    }
    echo '부모 변수 ', $original, PHP_EOL;
    echo '자식 변수 ', $local, PHP_EOL;
    echo '공유 파일 ', stream_get_contents($sharedFile), PHP_EOL;
} finally {
    fclose($sharedFile);
}
