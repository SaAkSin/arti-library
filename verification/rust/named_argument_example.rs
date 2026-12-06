struct ShippingLabel {
    code: &'static str,
    copies: u32,
}

fn shipping_label(options: ShippingLabel) -> String {
    format!("{}:{}", options.code, options.copies)
}

fn main() {
    let options = ShippingLabel { copies: 1, code: "N3" };
    println!("{}", shipping_label(options));
}
