struct CounterTag;

impl CounterTag {
    fn label(&self) -> &'static str {
        "창구"
    }
}

fn display_tag<F>(label: F) -> String
where
    F: Fn() -> &'static str,
{
    format!("[{}]", label())
}

fn main() {
    let tag = CounterTag;
    println!("{}", display_tag(|| tag.label()));
}
