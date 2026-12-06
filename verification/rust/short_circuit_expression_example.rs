fn scan_label() -> bool {
    println!("스캔");
    true
}

fn main() {
    let available = false;
    println!("{}", available && scan_label());
    println!("{}", !available || scan_label());
    println!("{}", available || scan_label());
}
