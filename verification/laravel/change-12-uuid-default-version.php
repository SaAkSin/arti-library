<?php

// HasUuids가 만드는 UUID의 버전 숫자(세 번째 묶음의 첫 글자)를 출력한다.
use Illuminate\Database\Eloquent\Concerns\HasUuids;
use Illuminate\Database\Eloquent\Model;

class Order extends Model
{
    use HasUuids;
}

$id = (new Order())->newUniqueId();
echo $id[14], PHP_EOL;
