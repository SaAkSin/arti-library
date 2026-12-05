<?php

$code = 500;
echo match ($code) {
    200 => 'ok',
    404 => 'missing',
};
