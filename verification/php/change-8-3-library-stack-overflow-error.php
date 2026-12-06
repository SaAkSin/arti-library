<?php

if (!isset($argv[1])) {
    $process = proc_open(
        [PHP_BINARY, '-n', '-d', 'memory_limit=512M', '-d', 'zend.max_allowed_stack_size=131072', __FILE__, 'worker'],
        [STDIN, STDOUT, STDERR],
        $pipes
    );
    exit(proc_close($process));
}

function walkDepth(int $depth): int
{
    if ($depth === 0) {
        return 0;
    }

    $step = static fn (int $total, int $next): int => $total + walkDepth($next);
    return 1 + array_reduce([$depth - 1], $step, 0);
}
try {
    echo walkDepth(1200);
} catch (Error $error) {
    echo str_contains($error->getMessage(), 'stack size') ? '스택 초과' : $error->getMessage();
}
