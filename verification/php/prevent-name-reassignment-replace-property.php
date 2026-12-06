<?php

final class Shipment
{
    public function __construct(public readonly Parcel $parcel)
    {
    }
}

final class Parcel
{
    public function __construct(public int $weight)
    {
    }
}

$shipment = new Shipment(new Parcel(strlen('box')));
$shipment->parcel->weight += 2;
$shipment->parcel = new Parcel(8);
