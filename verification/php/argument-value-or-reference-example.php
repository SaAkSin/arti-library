<?php

function reviseLabel($copies, $label)
{
    $copies++;
    $label->code = '수정';
    $label = (object) array('code' => '지역');
    echo $copies, ':', $label->code, PHP_EOL;
}

function replaceCount(&$copies)
{
    $copies = 9;
}

$copies = 2;
$label = (object) array('code' => '원본');
reviseLabel($copies, $label);
echo $copies, ':', $label->code, PHP_EOL;
replaceCount($copies);
echo $copies;
