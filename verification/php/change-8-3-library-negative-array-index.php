<?php

$days = [];
$days[-4] = '첫날';
$days[] = '둘째 날';
echo implode(',', array_keys($days));
