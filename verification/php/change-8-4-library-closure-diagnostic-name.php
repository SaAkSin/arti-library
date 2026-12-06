<?php

function createIdentifier(): Closure { return fn () => 6; }
$name = (new ReflectionFunction(createIdentifier()))->getName();
echo str_contains($name, 'createIdentifier') ? '함수 이름 포함' : '클로저 이름만';
