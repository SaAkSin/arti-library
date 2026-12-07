<?php

$code = <<<'PHP'
echo "준비\n";
if (trim(fgets(STDIN)) !== "시작") {
    exit(1);
}
echo "완료\n";
PHP;

$workers = [];
for ($index = 0; $index < 2; $index++) {
    $child = proc_open([PHP_BINARY, '-n', '-r', $code], [0 => ['pipe', 'r'], 1 => ['pipe', 'w']], $pipes);
    if (!is_resource($child)) {
        throw new RuntimeException('작업을 시작하지 못했습니다.');
    }
    $workers[] = [$child, $pipes[0], $pipes[1]];
}

$ready = 0;
foreach ($workers as [$child, $input, $output]) {
    $ready += (int) (trim(fgets($output)) === '준비');
}
echo '준비 ', $ready, PHP_EOL;

foreach ($workers as [$child, $input, $output]) {
    fwrite($input, "시작\n");
    fclose($input);
}

$completed = 0;
foreach ($workers as [$child, $input, $output]) {
    $completed += (int) (trim(fgets($output)) === '완료');
    fclose($output);
    if (proc_close($child) !== 0) {
        throw new RuntimeException('자식 프로세스가 실패했습니다.');
    }
}
echo '완료 ', $completed, PHP_EOL;
