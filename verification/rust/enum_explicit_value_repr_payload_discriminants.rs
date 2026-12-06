#[repr(u8)]
enum Receipt {
    Desk(u8) = 3,
    Locker { slot: u8 } = 9,
}

fn slot(receipt: Receipt) -> u8 {
    match receipt {
        Receipt::Desk(number) => number,
        Receipt::Locker { slot } => slot,
    }
}

fn main() {
    println!("{} {}", slot(Receipt::Desk(4)), slot(Receipt::Locker { slot: 7 }));
}
