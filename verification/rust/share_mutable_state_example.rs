use std::sync::{Arc, Mutex};
use std::thread;

fn main() {
    let totals = Arc::new(Mutex::new(vec![0, 0]));
    let original = totals.lock().unwrap().clone();

    let mut workers = Vec::new();
    for (index, value) in [(0, 21), (1, 23)].iter().copied() {
        let totals = Arc::clone(&totals);
        workers.push(thread::spawn(move || {
            totals.lock().unwrap()[index] = value;
        }));
    }
    for work in workers {
        work.join().unwrap();
    }

    println!("공유 {:?}", *totals.lock().unwrap());
    println!("복사 {:?}", original);
}
