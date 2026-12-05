<?php

use Illuminate\Database\Eloquent\Model;

class Member extends Model
{
    protected function casts(): array
    {
        return [
            'is_admin' => 'boolean',
            'preferences' => 'array',
        ];
    }
}

$member = (new Member())->forceFill([
    'is_admin' => '1',
    'preferences' => ['theme' => 'dark'],
]);

var_dump($member->is_admin);
echo $member->getAttributes()['preferences'], PHP_EOL;
echo $member->preferences['theme'], PHP_EOL;
