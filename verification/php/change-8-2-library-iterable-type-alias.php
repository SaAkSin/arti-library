<?php

function eachItem(iterable|int $items): void {}
$parameter = (new ReflectionFunction('eachItem'))->getParameters()[0];
$types = array_map(static fn ($type) => $type->getName(), $parameter->getType()->getTypes());
sort($types);
echo implode(',', $types);
