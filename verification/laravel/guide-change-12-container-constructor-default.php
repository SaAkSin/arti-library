<?php

use Illuminate\Container\Container;

class CatalogClock {}
class Listing
{
    public function __construct(public ?CatalogClock $clock = null) {}
}
$listing = (new Container())->make(Listing::class);
echo $listing->clock === null ? '기본값 null' : '클래스 주입';
