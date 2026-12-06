<?php

foreach ([1, 2, 3, 4, 5] as $ticket) {
    if ($ticket === 2) {
        continue;
    }
    if ($ticket === 4) {
        break;
    }
    echo $ticket, PHP_EOL;
}
echo '반복 끝';
