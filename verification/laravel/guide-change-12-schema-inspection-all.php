<?php

use Illuminate\Database\SQLiteConnection;

$connection = new SQLiteConnection(new PDO('sqlite::memory:'));
$connection->statement("attach database ':memory:' as archive");
$connection->statement('create table inventory (code text)');
$connection->statement('create table archive.sales (code text)');

$listing = $connection->getSchemaBuilder()->getTableListing();
sort($listing);
echo implode(',', $listing);
