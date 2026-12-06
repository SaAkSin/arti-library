<?php

final class Formatter
{
    public function __call(string $method, array $arguments): string { return $arguments['subject']; }
}
$format = (new Formatter())->subjectLine(...);
echo $format(subject: '요약');
