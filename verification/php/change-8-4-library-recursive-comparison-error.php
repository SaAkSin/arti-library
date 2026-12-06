<?php

$first = new stdClass();
$second = new stdClass();
$first->next = $first;
$second->next = $second;
try {
    $same = $first == $second;
} catch (Error $error) {
    echo '비교 오류';
}
