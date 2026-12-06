<?php

final class StopListing extends Exception
{
}

function listing()
{
    try {
        yield '첫째';
        echo '본문:';
        return '완료';
    } finally {
        echo '정리:';
    }
}

$natural = listing();
echo $natural->current(), ':';
$natural->next();
echo $natural->getReturn(), ':';

$early = listing();
echo $early->current(), ':';
try {
    $early->throw(new StopListing());
} catch (StopListing $stop) {
    echo '중단:';
}
echo $early->valid() ? '열림' : '종료';
