<?php

class BasePoint { protected readonly int $length; }
trait Measured { protected readonly int $length; }
class Metric extends BasePoint { use Measured; }
echo (new ReflectionClass(Metric::class))->getProperty('length')->getDeclaringClass()->getName();
