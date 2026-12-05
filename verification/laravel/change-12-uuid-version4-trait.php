<?php

use Illuminate\Database\Eloquent\Concerns\HasVersion4Uuids;
use Illuminate\Database\Eloquent\Model;

class Invoice extends Model
{
    use HasVersion4Uuids;
}

$id = (new Invoice())->newUniqueId();
echo $id[14], PHP_EOL;
