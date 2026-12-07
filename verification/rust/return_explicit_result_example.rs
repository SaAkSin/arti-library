fn remaining_slots(reserved: u32) -> Result<u32, &'static str> {
    if reserved > 4 {
        Err("예약 상한 초과")
    } else {
        Ok(4 - reserved)
    }
}

fn main() {
    for reserved in 4..6 {
        match remaining_slots(reserved) {
            Ok(count) => println!("{}", count),
            Err(reason) => println!("{}", reason),
        }
    }
}
