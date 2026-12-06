<?php

enum Phase { case Ready; }
function isExpected(mixed $value, bool $expected): bool { return $value == $expected; }
echo isExpected(Phase::Ready, true) ? '같음' : '다름';
