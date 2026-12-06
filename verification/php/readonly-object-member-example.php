<?php

final class Parcel
{
    public readonly object $bin;

    public function __construct(object $bin)
    {
        $this->bin = $bin;
    }
}

$parcel = new Parcel((object) ['stock' => 2]);
++$parcel->bin->stock;
echo $parcel->bin->stock, ':';
try {
    $parcel->bin = (object) ['stock' => 0];
} catch (Error $error) {
    echo '재대입 거부';
}
