fn main() {
    let absent: Option<&str> = None;
    let empty = Some("");
    let zero = Some(0);
    let disabled = Some(false);
    println!("{} {} {} {}", absent.is_none(), empty.is_none(), zero.is_none(), disabled.is_none());
}
