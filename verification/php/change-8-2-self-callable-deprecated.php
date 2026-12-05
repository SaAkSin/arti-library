<?php

final class Greeter
{
    public static function hello(): string
    {
        return 'hello';
    }

    public static function run(): string
    {
        return call_user_func('self::hello');
    }
}

echo Greeter::run(), "\n";
