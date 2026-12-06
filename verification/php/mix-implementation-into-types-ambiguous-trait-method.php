<?php

trait FirstTag
{
    public function label()
    {
        return '첫째';
    }
}

trait SecondTag
{
    public function label()
    {
        return '둘째';
    }
}

class ShelfTag
{
    use FirstTag, SecondTag;
}
