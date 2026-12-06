<?php

if (debug_backtrace(DEBUG_BACKTRACE_IGNORE_ARGS, 1) === []) {
    echo '프로그램 시작', PHP_EOL;
}

if (debug_backtrace(DEBUG_BACKTRACE_IGNORE_ARGS, 1) === []) {
    ob_start();
    require __FILE__;
    $includedOutput = ob_get_clean();
    echo $includedOutput === '' ? '가져오기: 출력 없음' : $includedOutput;
}
