<?php

class ShelfTag
{
    private $label;

    public function __construct($label)
    {
        $this->label = $label;
    }

    public function __toString()
    {
        return '[' . $this->label . ']';
    }
}

$tag = new ShelfTag('저온');
echo '표시=', $tag;
