use std::cell::Cell;

fn reserve(count: i32) -> Option<i32> {
    if count < 0 { None } else { Some(count) }
}

fn label(start: Option<i32>, calls: &Cell<u32>) -> Option<String> {
    let count = reserve(start?)?;
    calls.set(calls.get() + 1);
    Some(format!("칸 {}", count))
}

fn main() {
    let calls = Cell::new(0);
    println!("{:?} {}", label(Some(0), &calls), calls.get());
    println!("{:?} {}", label(Some(-1), &calls), calls.get());
    println!("{:?} {}", label(None, &calls), calls.get());
}
