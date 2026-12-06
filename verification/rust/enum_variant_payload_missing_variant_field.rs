enum Receipt {
    Desk { counter: u32 },
    Locker(String),
}

fn main() {
    let _receipt = Receipt::Desk {};
}
