use std::convert::TryFrom;

#[derive(Debug)]
enum ReceiptCode {
    Desk,
    Locker,
}

impl TryFrom<u8> for ReceiptCode {
    type Error = u8;

    fn try_from(input: u8) -> Result<Self, Self::Error> {
        match input {
            3 => Ok(ReceiptCode::Desk),
            9 => Ok(ReceiptCode::Locker),
            unknown => Err(unknown),
        }
    }
}

fn main() {
    println!("{:?}", ReceiptCode::try_from(3));
    println!("{:?}", ReceiptCode::try_from(9));
    println!("{:?}", ReceiptCode::try_from(90));
}
