<?php

$letters = ['first' => '봄', 'next' => '여름', 'third' => '가을', 'last' => '겨울'];
unset($letters['first'], $letters['third']);
$visited = [];
foreach ($letters as $slot => &$season) {
    $visited[] = $season;
    if ($slot === 'last' && !isset($saved)) {
        $saved = $letters;
        $letters['following'] = '새봄';
    }
}
unset($season);
echo implode(',', $visited), '/', implode(',', array_keys($saved));
