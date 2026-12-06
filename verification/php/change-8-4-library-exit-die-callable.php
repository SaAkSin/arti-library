<?php

declare(strict_types=1);
try {
    exit(false);
} catch (TypeError $error) {
    echo '타입 오류';
}
