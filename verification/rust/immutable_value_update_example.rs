struct Label {
    size: &'static str,
    color: &'static str,
}

fn main() {
    let original = Label { size: "small", color: "blue" };
    let updated = Label { size: "large", ..original };

    println!("{} {} {}", original.size, updated.size, updated.color);
}
