<?php

use Illuminate\Database\Eloquent\Casts\Attribute;
use Illuminate\Database\Eloquent\Model;

final class ShelfLabel extends Model
{
    protected function heading(): Attribute
    {
        return Attribute::make(
            get: fn (string $value): string => trim($value),
        );
    }
}
$label = (new ShelfLabel())->forceFill(['heading' => '  2층  ']);
echo '['.$label->heading.']';
