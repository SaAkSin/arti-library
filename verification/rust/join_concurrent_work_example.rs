use std::{panic, thread};

fn main() {
    panic::set_hook(Box::new(|_| {}));
    let count = thread::spawn(|| 21 * 2);
    let faulty = thread::spawn(|| panic!("수량 오류"));

    println!("반환 {}", count.join().unwrap());
    println!("패닉 확인 {}", faulty.join().is_err());
}
