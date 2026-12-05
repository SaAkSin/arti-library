<?php

function canPublish(?string $title): bool
{
    if (! $title) {
        return false;
    }

    return true;
}
