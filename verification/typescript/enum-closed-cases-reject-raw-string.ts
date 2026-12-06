enum Phase {
    Queued = "queued",
    Stored = "stored",
}

function displayPhase(phase: Phase): string {
    return phase.toUpperCase();
}

displayPhase("queued");
