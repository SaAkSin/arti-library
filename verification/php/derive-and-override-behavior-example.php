<?php

class Label
{
    public function heading()
    {
        return '수납';
    }

    public function caption()
    {
        return '일반';
    }
}

class PriorityLabel extends Label
{
    #[\Override]
    public function caption()
    {
        return parent::caption() . ' / 우선';
    }
}

$label = new PriorityLabel();
echo $label->heading(), ':', $label->caption();
