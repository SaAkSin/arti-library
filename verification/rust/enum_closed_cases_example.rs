enum Phase {
    Queued,
    Stored,
}

fn display_phase(phase: Phase) -> &'static str {
    match phase {
        Phase::Queued => "대기",
        Phase::Stored => "보관",
    }
}

fn main() {
    println!("{} {}", display_phase(Phase::Queued), display_phase(Phase::Stored));
}
