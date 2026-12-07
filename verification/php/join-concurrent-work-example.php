<?php

$code = <<<'PHP'
$quantity = (int) $argv[1];
if ($quantity < 0) {
    echo "수량 오류\n";
    exit(2);
}
echo $quantity * 2, PHP_EOL;
PHP;

$workers = [];
foreach ([21, -1] as $quantity) {
    $child = proc_open([PHP_BINARY, '-n', '-r', $code, '--', (string) $quantity], [1 => ['pipe', 'w']], $pipes);
    if (!is_resource($child)) {
        throw new RuntimeException('작업을 시작하지 못했습니다.');
    }
    $workers[] = [$child, $pipes[1]];
}

foreach ($workers as [$child, $output]) {
    $result = trim(stream_get_contents($output));
    fclose($output);
    $status = proc_close($child);
    if ($status === 0) {
        echo '반환 ', $result, PHP_EOL;
    } else {
        echo '실패 ', $status, ' ', $result, PHP_EOL;
    }
}
