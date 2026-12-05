<?php

use Illuminate\Database\Eloquent\Concerns\HasVersion7Uuids;
use Illuminate\Database\Eloquent\Model;

class Shipment extends Model
{
    use HasVersion7Uuids;
}

$id = (new Shipment())->newUniqueId();
echo $id[14], PHP_EOL;
