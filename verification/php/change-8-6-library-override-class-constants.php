<?php

class Box
{
    public const SIZE = 6;
}
class SmallBox extends Box
{
    #[\Override]
    public const SIZE = 2;
}
echo SmallBox::SIZE;
