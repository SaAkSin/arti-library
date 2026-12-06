<?php

class Locker
{
    private $contents = 4;

    public function stock()
    {
        return $this->contents;
    }
}

$locker = new Locker();
echo $locker->stock();
