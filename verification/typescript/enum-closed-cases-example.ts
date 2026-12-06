enum Phase {
    Queued = "queued",
    Stored = "stored",
}

function displayPhase(phase: Phase): string {
    return phase.toUpperCase();
}

console.log(displayPhase(Phase.Queued), displayPhase(Phase.Stored));
