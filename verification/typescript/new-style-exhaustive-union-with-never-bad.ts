type Visit = { kind: "entry"; seat: number } | { kind: "left" };
function visitStatus(visit: Visit): number {
    switch (visit.kind) {
        case "entry": return visit.seat;
        default: { const missing: never = visit; return missing; }
    }
}
