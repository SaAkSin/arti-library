<?php

class Counter { public int $total = 1; }
define('COUNTER', new Counter());
COUNTER->total = 7;
echo COUNTER->total;
