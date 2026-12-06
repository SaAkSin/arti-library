<?php

$base = [7 => 'A', 'mode' => 'draft'];
$override = [99 => 'B', 'mode' => 'ready'];
$merged = [...$base, ...$override];
echo json_encode($merged), "\n";
echo $base['mode'], "\n";
