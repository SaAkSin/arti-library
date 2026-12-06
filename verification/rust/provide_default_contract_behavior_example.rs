trait ReceiptLabel {
    fn location(&self) -> &'static str;

    fn label(&self) -> String {
        format!("수령: {}", self.location())
    }
}

struct DeskLabel;

impl ReceiptLabel for DeskLabel {
    fn location(&self) -> &'static str {
        "창구"
    }
}

struct LockerLabel;

impl ReceiptLabel for LockerLabel {
    fn location(&self) -> &'static str {
        "보관함"
    }

    fn label(&self) -> String {
        format!("비대면: {}", self.location())
    }
}

fn main() {
    println!("{} {}", DeskLabel.label(), LockerLabel.label());
}
