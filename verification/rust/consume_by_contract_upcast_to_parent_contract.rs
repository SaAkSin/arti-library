trait ReceiptLabel {
    fn label(&self) -> &'static str;
}

trait ScannableLabel: ReceiptLabel {
    fn serial(&self) -> u32;
}

struct LockerLabel;

impl ReceiptLabel for LockerLabel {
    fn label(&self) -> &'static str {
        "보관함"
    }
}

impl ScannableLabel for LockerLabel {
    fn serial(&self) -> u32 {
        7
    }
}

fn display_tag(tag: &dyn ReceiptLabel) -> String {
    format!("[{}]", tag.label())
}

fn main() {
    let item: &dyn ScannableLabel = &LockerLabel;
    println!("{} {}", display_tag(item), item.serial());
}
