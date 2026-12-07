<?php

function readManifest($available)
{
    if (!$available) {
        throw new Exception('목록 없음');
    }
    return '읽기 완료';
}

foreach (array(true, false) as $available) {
    try {
        echo readManifest($available), "\n";
    } catch (Exception $problem) {
        echo '처리: ', $problem->getMessage(), "\n";
    }
}
