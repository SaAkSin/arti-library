<?php

class Shelf
{
    public function label()
    {
        return '공통';
    }
}

class OpenShelf extends Shelf
{
    #[\Override]
    public function lable()
    {
        return '오타';
    }
}

echo (new OpenShelf())->label();
