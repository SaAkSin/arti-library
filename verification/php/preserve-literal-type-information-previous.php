<?php

declare(strict_types=1);

function acceptReady(bool $ready): bool
{
    if ($ready !== true) {
        throw new InvalidArgumentException('준비 값은 true여야 합니다.');
    }

    return $ready;
}

echo acceptReady(true) ? '준비' : '대기', PHP_EOL;
