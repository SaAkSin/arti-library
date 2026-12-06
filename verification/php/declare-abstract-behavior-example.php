<?php

abstract class Shipment
{
    abstract protected function destination();

    public function label()
    {
        return '행선지: ' . $this->destination();
    }
}

class PickupShipment extends Shipment
{
    protected function destination()
    {
        return '서쪽 창고';
    }
}

$shipment = new PickupShipment();
echo $shipment->label();
