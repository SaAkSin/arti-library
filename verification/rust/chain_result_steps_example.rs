use std::cell::Cell;

fn reserve(count: u32) -> Result<u32, &'static str> {
    if count > 2 { Err("재고 부족") } else { Ok(count) }
}

fn label(start: Result<u32, &'static str>, calls: &Cell<u32>) -> Result<String, &'static str> {
    let count = reserve(start?)?;
    calls.set(calls.get() + 1);
    Ok(format!("묶음 {}", count))
}

fn main() {
    let calls = Cell::new(0);
    println!("{:?} {}", label(Ok(2), &calls), calls.get());
    println!("{:?} {}", label(Ok(3), &calls), calls.get());
    println!("{:?} {}", label(Err("주문 없음"), &calls), calls.get());
}
