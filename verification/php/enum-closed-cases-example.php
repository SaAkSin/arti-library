<?php

enum Phase
{
    case Queued;
    case Stored;
}

function displayPhase(Phase $phase): string
{
    return $phase->name;
}

echo displayPhase(Phase::Queued), ':', displayPhase(Phase::Stored);
