<?php

use Illuminate\Database\Capsule\Manager as DB;
use Illuminate\Database\Eloquent\Model;
use Illuminate\Queue\SerializesModels;

class CatalogEntry extends Model
{
    public function store() { return $this->belongsTo(StoreEntry::class); }
}
class StoreEntry extends Model {}
class RefreshQueueItem
{
    use SerializesModels;

    public function __construct(public $entries) {}
}
$database = new DB();
$database->addConnection(['driver' => 'sqlite', 'database' => ':memory:']);
$database->bootEloquent();
$connection = $database->getConnection();
$connection->statement('create table store_entries (id integer primary key, label text)');
$connection->statement('create table catalog_entries (id integer primary key, store_id integer)');
$connection->table('store_entries')->insert(['id' => 1, 'label' => '북쪽']);
$connection->table('catalog_entries')->insert(['id' => 2, 'store_id' => 1]);

$message = new RefreshQueueItem(CatalogEntry::with('store')->get());
$restored = unserialize(serialize($message))->entries->first();
echo $restored->relationLoaded('store') ? $restored->store->label : '관계 미로드';
