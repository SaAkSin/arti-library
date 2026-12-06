<?php

function labelWidth(): int
    {
        $padding = 4;
        return 12 + $padding;
    }

    labelWidth();
echo $padding === null ? 'unset' : 'set';
