<?php

function markInspected(array &$record): void
{
    $record['inspected'] = true;
}

$record = ['label' => '북쪽', 'inspected' => false];
$copy = $record;
markInspected($record);
echo '원본: ', $record['label'], ' ', ($record['inspected'] ? '확인' : '대기'), PHP_EOL;
echo '복사본: ', ($copy['inspected'] ? '확인' : '대기'), PHP_EOL;
