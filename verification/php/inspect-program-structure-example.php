<?php

final class Station
{
    public function sample(string $room, int $limit = 2): int
    {
        return $limit;
    }
}

$class = new ReflectionClass(Station::class);
$method = $class->getMethod('sample');
echo '타입: ', $class->getShortName(), PHP_EOL;
echo '메서드: ', $method->getName(), PHP_EOL;
foreach ($method->getParameters() as $parameter) {
    echo $parameter->getName(), ': ', $parameter->getType()->getName(), PHP_EOL;
}
echo '반환: ', $method->getReturnType()->getName(), PHP_EOL;
