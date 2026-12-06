<?php

$stock = ['north' => 4, 'east' => 0, 'south' => 3];
$available = array_filter($stock, static fn(int $count): bool => $count > 0);

echo implode(',', array_keys($available)), ':', implode(',', $available);
