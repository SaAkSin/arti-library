<?php

function shippingLabel($code, $copies = 1, $mode = '일반')
{
    return $code . ':' . $copies . ':' . $mode;
}

echo shippingLabel(mode: '긴급', code: 'N3');
