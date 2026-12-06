#[repr(u8)]
enum ReceiptCode {
    Desk = 3,
    Locker = 9,
}

fn main() {
    let code = ReceiptCode::Desk;
    println!("{} {}", code as u8, ReceiptCode::Locker as u8);
}
