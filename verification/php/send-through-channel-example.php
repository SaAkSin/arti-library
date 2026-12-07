<?php

$code = <<<'PHP'
foreach ([['quantity' => 2], ['quantity' => 3]] as $message) {
    echo json_encode($message, JSON_THROW_ON_ERROR), PHP_EOL;
}
PHP;

$child = proc_open([PHP_BINARY, '-n', '-r', $code], [1 => ['pipe', 'w']], $pipes);
if (!is_resource($child)) {
    throw new RuntimeException('작업을 시작하지 못했습니다.');
}
$received = 0;
$total = 0;
while (($line = fgets($pipes[1])) !== false) {
    $message = json_decode($line, true, 512, JSON_THROW_ON_ERROR);
    $received++;
    $total += $message['quantity'];
}
fclose($pipes[1]);
if (proc_close($child) !== 0) {
    throw new RuntimeException('전송 작업이 실패했습니다.');
}
echo '접수 ', $received, PHP_EOL;
echo '합계 ', $total, PHP_EOL;
