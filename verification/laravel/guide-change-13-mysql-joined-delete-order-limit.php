<?php

use Illuminate\Database\MySqlConnection;

$connection = new MySqlConnection(new PDO('sqlite::memory:'), 'catalog');
$queries = $connection->pretend(function () use ($connection): void {
    $connection->table('labels')
        ->join('products', 'labels.product_id', '=', 'products.id')
        ->where('products.archived', '=', true)
        ->orderBy('labels.id')
        ->limit(2)
        ->delete();
});
$sql = strtolower($queries[0]['query']);
echo str_contains($sql, 'order by') && str_contains($sql, 'limit 2')
    ? '정렬 및 건수 제한 포함'
    : '정렬 및 건수 제한 빠짐';
