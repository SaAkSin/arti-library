<?php

function addMark(?stdClass $batch = new stdClass())
{
    if ($batch === null) {
        return '없음';
    }
    $batch->marks = ($batch->marks ?? 0) + 1;
    return $batch->marks;
}

echo addMark(), ' ', addMark(), ' ', addMark(null);
