enum Receipt {
    Desk { counter: u32 },
    Locker(String),
}

fn describe(receipt: Receipt) -> String {
    match receipt {
        Receipt::Desk { counter } => format!("창구 {}", counter),
        Receipt::Locker(pin) => format!("보관함 {}", pin),
    }
}

fn main() {
    let desk = Receipt::Desk { counter: 4 };
    let locker = Receipt::Locker(String::from("L7"));
    println!("{} {}", describe(desk), describe(locker));
}
