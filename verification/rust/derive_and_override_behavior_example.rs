trait Label {
    fn heading(&self) -> &'static str {
        "수납"
    }

    fn caption(&self) -> &'static str {
        "일반"
    }
}

struct PriorityLabel;

impl Label for PriorityLabel {
    fn caption(&self) -> &'static str {
        "우선"
    }
}

fn main() {
    let label = PriorityLabel;
    println!("{} {}", label.heading(), label.caption());
}
