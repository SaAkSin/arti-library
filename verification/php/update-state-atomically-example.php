<?php

$code = <<<'PHP'
for ($index = 0; $index < 20; $index++) {
    echo "1\n";
}
PHP;

$workers = [];
for ($index = 0; $index < 2; $index++) {
    $child = proc_open([PHP_BINARY, '-n', '-r', $code], [1 => ['pipe', 'w']], $pipes);
    if (!is_resource($child)) {
        throw new RuntimeException('작업을 시작하지 못했습니다.');
    }
    $workers[] = [$child, $pipes[1]];
}

$accepted = 0;
$total = 0;
foreach ($workers as [$child, $output]) {
    while (($line = fgets($output)) !== false) {
        if (trim($line) !== '1') {
            throw new RuntimeException('잘못된 갱신 요청입니다.');
        }
        $total += (int) $line;
        $accepted++;
    }
    fclose($output);
    if (proc_close($child) !== 0) {
        throw new RuntimeException('자식 프로세스가 실패했습니다.');
    }
}
echo '접수 ', $accepted, PHP_EOL;
echo '최종 값 ', $total, PHP_EOL;
