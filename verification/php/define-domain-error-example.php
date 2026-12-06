<?php

class MissingShippingLabel extends Exception
{
    private $shipment;

    public function __construct($shipment)
    {
        parent::__construct('배송표 없음');
        $this->shipment = $shipment;
    }

    public function shipment()
    {
        return $this->shipment;
    }
}

try {
    throw new MissingShippingLabel('S-42');
} catch (MissingShippingLabel $problem) {
    echo $problem->getMessage(), ': ', $problem->shipment(), "\n";
}
