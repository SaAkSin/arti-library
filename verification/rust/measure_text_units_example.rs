fn main() {
    let text = "A한😀e\u{0301}";
    println!("{} {} {}", text.len(), text.encode_utf16().count(), text.chars().count());
    println!("{:?} {:?}", text.get(1..4), text.get(1..2));
}
