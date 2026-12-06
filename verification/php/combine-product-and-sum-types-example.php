<?php

final class Pickup
{
    public function __construct(public string $branch, public int $locker)
    {
    }
}

final class Delivery
{
    public function __construct(public string $street, public int $floor)
    {
    }
}

function destination(Pickup|Delivery $route): string
{
    if ($route instanceof Pickup) {
        return $route->branch . '/' . $route->locker;
    }

    return $route->street . '/' . $route->floor;
}

echo destination(new Pickup('서관', 7)), ':', destination(new Delivery('북로', 2));
