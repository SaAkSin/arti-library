<?php

use Illuminate\Database\Eloquent\Model;

final class Edition extends Model
{
    protected $fillable = ['title'];
}

$edition = new Edition(['title' => '초판', 'visibility' => 'private']);
echo implode(',', array_keys($edition->getAttributes()));
