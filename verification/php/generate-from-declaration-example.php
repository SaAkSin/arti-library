<?php

final class Station
{
    public int $north = 21;
    public int $south = 23;
}

function getters(object $instance): array
{
    $fields = (new ReflectionObject($instance))->getProperties(ReflectionProperty::IS_PUBLIC);
    $readers = [];
    foreach ($fields as $field) {
        if (!$field->isStatic()) {
            $readers[$field->getName()] = static fn (): mixed => $field->getValue($instance);
        }
    }
    return $readers;
}

$station = new Station();
$read = getters($station);
ksort($read);
echo '생성: ', implode(' ', array_keys($read)), PHP_EOL;
$station->north = 25;
echo '조회: ', $read['north'](), ' ', $read['south'](), PHP_EOL;
