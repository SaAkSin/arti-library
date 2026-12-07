<?php

function inspectTempFile(bool $fail): void
{
    $handle = tmpfile();
    if ($handle === false) {
        throw new RuntimeException('파일을 열지 못했습니다.');
    }

    try {
        try {
            fwrite($handle, '측정');
            if ($fail) {
                throw new LogicException('작업 실패');
            }
            echo '작업 완료', PHP_EOL;
        } finally {
            fclose($handle);
            echo is_resource($handle) ? '열림' : '반납', PHP_EOL;
        }
    } catch (LogicException $error) {
        echo $error->getMessage(), PHP_EOL;
    }
}

inspectTempFile(false);
inspectTempFile(true);
