<?php

echo '끝 제외', PHP_EOL;
for ($seat = 2; $seat < 5; $seat++) {
    echo $seat, PHP_EOL;
}

echo '끝 포함', PHP_EOL;
for ($seat = 2; $seat <= 5; $seat++) {
    echo $seat, PHP_EOL;
}
