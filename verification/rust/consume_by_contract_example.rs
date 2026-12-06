trait ReceiptLabel {
    fn label(&self) -> &'static str;
}

struct DeskLabel;

impl ReceiptLabel for DeskLabel {
    fn label(&self) -> &'static str {
        "창구"
    }
}

struct LockerLabel;

impl ReceiptLabel for LockerLabel {
    fn label(&self) -> &'static str {
        "보관함"
    }
}

fn display_tag(tag: &dyn ReceiptLabel) -> String {
    format!("[{}]", tag.label())
}

fn main() {
    let tags: [&dyn ReceiptLabel; 2] = [&DeskLabel, &LockerLabel];
    for tag in tags.iter() {
        print!("{}", display_tag(*tag));
    }
}
