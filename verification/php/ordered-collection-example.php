<?php

$schedule = ['A', 'B', 'A'];
echo implode(',', $schedule), "\n";
echo $schedule[1], "\n";

unset($schedule[1]);
echo implode(',', array_keys($schedule)), "\n";
