<?php

$order = ['copies' => 7, 'size' => 'A4'];
['size' => $size, 'copies' => $copies] = $order;
echo $copies, ' ', $size;
