use std::cell::Cell;

fn main() {
    let desks = [4, 6, 8];
    let calls = Cell::new(0);
    let mut labels = desks.iter().map(|desk| {
        calls.set(calls.get() + 1);
        format!("D{}", desk)
    });

    println!("{}", calls.get());
    println!("{} {}", labels.next().unwrap(), calls.get());
    println!("{} {}", labels.next().unwrap(), calls.get());
}
