<?php

use Illuminate\Database\MariaDbConnection;
use Illuminate\Database\MySqlConnection;

foreach ([MySqlConnection::class, MariaDbConnection::class] as $driver) {
    $connection = new $driver(new PDO('sqlite::memory:'), 'catalog');
    try {
        $queries = $connection->pretend(fn () => $connection->table('labels')->upsert(
            [['code' => 'A2', 'label' => '새 상품']],
            [],
            ['label'],
        ));
        echo count($queries), PHP_EOL;
    } catch (InvalidArgumentException $error) {
        echo str_contains($error->getMessage(), 'unique columns') ? '고유 기준 필요' : $error->getMessage();
        echo PHP_EOL;
    }
}
