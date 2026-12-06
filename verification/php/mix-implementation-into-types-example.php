<?php

trait Tagged
{
    abstract public function code();

    public function tag()
    {
        return '[' . $this->code() . ']';
    }

    public function fileLabel()
    {
        return '보관 ' . $this->tag();
    }
}

class Desk
{
    use Tagged;

    public function code()
    {
        return 'D4';
    }
}

class Locker
{
    use Tagged;

    public function code()
    {
        return 'L7';
    }
}

$desk = new Desk();
$locker = new Locker();
echo $desk->fileLabel(), ':', $locker->fileLabel();
