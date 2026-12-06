<?php

use Illuminate\Database\Capsule\Manager as DB;
use Illuminate\Database\Eloquent\Model;

class StockRow extends Model
{
    protected static function booted(): void
    {
        static::addGlobalScope('published', fn ($query) => $query->where('published', true));
    }
}
$database = new DB();
$database->addConnection(['driver' => 'sqlite', 'database' => ':memory:']);
$database->bootEloquent();

$sql = StockRow::query()->where(function ($nested) {
    $nested->withoutGlobalScope('published')->where('aisle', 4);
})->toSql();
echo str_contains($sql, '"published"') ? '스코프 적용' : '스코프 제거';
