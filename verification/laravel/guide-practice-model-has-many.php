<?php

use Illuminate\Database\Capsule\Manager as DB;
use Illuminate\Database\Eloquent\Model;
use Illuminate\Database\Eloquent\Relations\HasMany;

final class BookVolume extends Model {}
final class LibraryBook extends Model
{
    public function volumes(): HasMany
    {
        return $this->hasMany(BookVolume::class);
    }
}
$database = new DB();
$database->addConnection(['driver' => 'sqlite', 'database' => ':memory:']);
$database->bootEloquent();
echo (new LibraryBook())->volumes()->getForeignKeyName();
