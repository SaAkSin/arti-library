<?php

class Layout
{
    public string $width = '넓음';
}
class CompactLayout extends Layout
{
    #[\Override]
    public string $width = '좁음';
}
echo (new CompactLayout())->width;
