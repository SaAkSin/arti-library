<?php

abstract class Route
{
    abstract public function destination();
}

class LocalRoute extends Route
{
}
