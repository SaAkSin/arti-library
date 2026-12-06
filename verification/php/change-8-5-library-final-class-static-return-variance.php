<?php

abstract class BaseModel
{
    abstract public static function create(): static;
}
final class ViewModel extends BaseModel
{
    public static function create(): self { return new self(); }
}
echo ViewModel::create()::class;
