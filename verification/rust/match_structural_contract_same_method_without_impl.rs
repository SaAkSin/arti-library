trait ReceiptLabel {
    fn label(&self) -> &'static str;
}

struct CounterTag;

impl CounterTag {
    fn label(&self) -> &'static str {
        "창구"
    }
}

fn display_tag<T: ReceiptLabel>(tag: &T) -> String {
    format!("[{}]", tag.label())
}

fn main() {
    println!("{}", display_tag(&CounterTag));
}
