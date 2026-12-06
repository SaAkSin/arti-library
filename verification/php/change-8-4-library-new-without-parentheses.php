<?php

final class Meter { public function __construct(public int $value) {} }
echo new Meter(7)->value;
