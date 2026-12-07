#[derive(Clone, PartialEq)]
struct Station {
    room: String,
    limit: u32,
}

fn main() {
    let original = Station { room: String::from("B"), limit: 2 };
    let mut duplicate = original.clone();
    println!("같은 필드: {}", original == duplicate);
    duplicate.limit = 3;
    println!("다른 필드: {}", original == duplicate);
    println!("원본: {} {}", original.room, original.limit);
}
