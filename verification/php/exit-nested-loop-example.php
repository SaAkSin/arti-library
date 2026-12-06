<?php

foreach ([1, 2] as $row) {
    foreach ([1, 2, 3] as $seat) {
        echo $row, ':', $seat, PHP_EOL;
        if ($row === 1 && $seat === 2) {
            break 2;
        }
    }
}
echo '반복 다음';
