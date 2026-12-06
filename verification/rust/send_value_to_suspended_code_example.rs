enum Receipt {
    Fresh,
    Waiting,
    Finished,
}

impl Receipt {
    fn start(&mut self) -> Option<&'static str> {
        if let Receipt::Fresh = self {
            *self = Receipt::Waiting;
            return Some("수량?");
        }
        None
    }

    fn resume(&mut self, count: u32) -> Option<u32> {
        if let Receipt::Waiting = self {
            *self = Receipt::Finished;
            return Some(count * 3);
        }
        None
    }
}

fn main() {
    let mut receipt = Receipt::Fresh;
    println!("{}", receipt.start().unwrap());
    println!("합계={}", receipt.resume(4).unwrap());
    println!("{:?}", receipt.resume(2));
}
