<?php

$values = [21, 23];
$statements = [];
foreach ($values as $value) {
    $statements[] = 'echo ' . var_export($value, true) . ', PHP_EOL;';
}
echo '생성한 문장: ', count($statements), PHP_EOL;
$process = proc_open(
    [PHP_BINARY, '-n', '-r', implode(PHP_EOL, $statements)],
    [1 => ['pipe', 'w']],
    $pipes,
);
if (!is_resource($process)) {
    throw new RuntimeException('생성한 소스를 실행하지 못했습니다.');
}
echo stream_get_contents($pipes[1]);
fclose($pipes[1]);
if (proc_close($process) !== 0) {
    throw new RuntimeException('생성한 소스의 실행이 실패했습니다.');
}
