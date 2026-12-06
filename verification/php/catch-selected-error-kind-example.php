<?php

function dispatch($known)
{
    try {
        if ($known) {
            throw new InvalidArgumentException('형식 오류');
        }
        throw new RuntimeException('연결 오류');
    } catch (InvalidArgumentException | UnexpectedValueException $problem) {
        echo '입력 수정: ', $problem->getMessage(), "\n";
    }
}

dispatch(true);
try {
    dispatch(false);
} catch (RuntimeException $problem) {
    echo '바깥 처리: ', $problem->getMessage(), "\n";
}
